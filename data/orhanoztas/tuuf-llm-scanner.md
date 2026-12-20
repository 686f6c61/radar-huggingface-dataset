# OrhanOztas/tuuf-llm-scanner

## Resumen

Tuuf LLM Scanner es una herramienta de linea de comandos para auditar repositorios de modelos alojados en Hugging Face antes de descargarlos o cargarlos. Desarrollada por OrhanOztas y publicada bajo licencia Apache-2.0, no es un modelo de lenguaje sino un escaner de seguridad de cadena de suministro: analiza el contenido que un repositorio puede inyectar silenciosamente en la ventana de contexto del usuario (plantillas de chat, caracteres ocultos, prompts de sistema por defecto) y los riesgos de ejecucion de codigo al cargar el modelo (pickle, `trust_remote_code`, cabeceras de safetensors).

La version 0.1.0 (fechada el 07.12.2026) implementa la primera fase (modulos M1-M4) con deteccion basada en patrones y un clasificador ONNX opcional (B30, alojado en `OrhanOztas/tuuf-mcp-firewall`, gated). El autor reporta que los falsos positivos se calibraron primero sobre 25 modelos populares y despues sobre informes de 6.846 repositorios populares y 6.656 repositorios riesgosos. La capa LLM y el modulo M5 (diferencia de pesos frente al modelo base) aun no estan disponibles.

Su relevancia actual radica en que los repositorios de Hugging Face pueden incluir plantillas Jinja maliciosas, tokens con caracteres invisibles o codigo ejecutable en `auto_map` que se dispara con `trust_remote_code=True`. El escaner realiza peticiones HTTP range para leer solo metadatos (cabeceras GGUF, cabeceras safetensors, `data.pkl` dentro de zips de PyTorch) sin descargar los pesos completos, y fija el commit auditado en el informe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: herramienta CLI de analisis estatico (patrones + clasificador ONNX opcional B30) |
| Parametros totales | No disponible (no es un modelo de lenguaje) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica al escaner; el modelo auxiliar B30 se distribuye como ONNX cuantizado de 641 MB |
| Idiomas soportados | Turco (documentacion y mensajes de la herramienta) |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica (paquete Python: wheel y sdist); modelo auxiliar en ONNX |

## Arquitectura y entrenamiento

Tuuf LLM Scanner no es una red neuronal entrenada de extremo a extremo, sino un pipeline de analisis estatico con dos capas: una capa determinista de reglas y patrones, y una capa opcional de clasificacion mediante el modelo B30 (`OrhanOztas/tuuf-mcp-firewall`), cargado con `onnxruntime` y `tokenizers`. El pipeline se organiza en cuatro modulos en la version 0.1.0:

- M1 (plantilla de chat): renderiza la plantilla Jinja en un entorno equivalente al de `transformers`, en un subproceso aislado y con sandbox, usando conversaciones de ejemplo. Detecta texto inyectado que el usuario no escribio, salidas condicionadas a cadenas disparadoras, fechas, longitud de conversacion o variables no estandar, mensajes de usuario o sistema descartados, escapes del sandbox via SSTI y texto sospechoso en ramas no ejecutadas. Fuentes: `tokenizer_config.json`, `chat_template.jinja`, `additional_chat_templates/`, `chat_template.json`, `processor_config.json` y metadatos GGUF.
- M2 (caracteres ocultos): detecta caracteres Unicode TAG (que se decodifican y muestran), selectores de variacion, controles bidi, caracteres de anchura cero, secuencias ANSI y alfabetos mezclados. Los JSON se parsean y se recorre cada valor, resolviendo escapes como `\u200b`.
- M3 (texto): inspecciona partes invisibles de la model card (comentarios HTML, `[//]: #`, elementos ocultos con CSS), prompts de sistema por defecto (`SYSTEM_PROMPT.txt`, `SYSTEM` en Modelfile, claves de configuracion), tokens anadidos que parecen frases y metadatos de GGUF y safetensors.
- M4 (codigo): analiza lo que importaria un pickle al cargarse (zip de PyTorch, formato PyTorch antiguo, `.npy`/`.npz`, joblib) sin ejecutar `unpickle` en ningun momento, revisa con AST los `.py` que se ejecutan con `trust_remote_code`, valida `auto_map`, y comprueba la consistencia y posibles bombas de cabecera en safetensors.

No se descargan pesos completos: los metadatos GGUF, la cabecera safetensors y el `data.pkl` interno del zip de PyTorch se leen con peticiones HTTP range. El informe queda vinculado al commit escaneado y a los hashes de fichero (LFS sha256). El autor no documenta datos de entrenamiento del clasificador B30 en la informacion disponible.

## Capacidades

- Escaneo remoto de repositorios de Hugging Face por ID (`org/model`) o fijando commit, rama o etiqueta (`org/model@<commit|dal|etiket>`).
- Escaneo local de directorios de modelo descargados y de ficheros GGUF individuales (`./model-Q4_K_M.gguf`).
- Deteccion de inyeccion de contexto via plantillas de chat Jinja, incluyendo texto condicionado a disparadores y descarte de mensajes de sistema o usuario.
- Deteccion de caracteres ocultos y de texto no visible en model cards, prompts de sistema y metadatos.
- Analisis estatico de riesgos de ejecucion de codigo al cargar: pickle, `auto_map`, `trust_remote_code`, cabeceras safetensors.
- Salida en tres formatos: `text`, `json` y `md` (`--format md -o raport.md`).
- Codigos de salida diferenciados para integrar en CI: 2 (hallazgo alto o critico), 1 (sospechoso), 0 (nada encontrado con los metodos conocidos), 3 (escaneo incompleto o no realizable).
- Opciones de ajuste: `--threshold`, `--ml-fp32`, `--ml off`, `--timeout`, `--max-gguf`, `--min-severity`, `--files`, `--quiet`.
- Modo `--ml auto` (por defecto): si el clasificador B30 no se puede cargar, continua solo con patrones y anota una advertencia al inicio del informe.
- La herramienta nunca declara un repositorio "limpio": el mejor resultado posible es "no se ha encontrado nada con los metodos conocidos".

## Casos de uso

- Auditoria previa a la descarga en pipelines de MLOps: ejecutar `tuuf-scan org/model` antes de incorporar un modelo al catalogo interno y usar el codigo de salida (0/1/2/3) para bloquear automaticamente en CI/CD cualquier repositorio con hallazgos altos o criticos.
- Revision de seguridad de modelos de terceros: comprobar plantillas de chat y prompts de sistema por defecto en repositorios de la comunidad antes de servirlos a usuarios finales, evitando que una plantilla manipulada inyecte instrucciones no visibles en la ventana de contexto.
- Verificacion de integridad de ficheros GGUF: el escaneo de metadatos GGUF y de tokens anadidos sospechosos permite validar modelos cuantizados descargados de fuentes no oficiales antes de cargarlos en llama.cpp u Ollama.
- Analisis de riesgos de `trust_remote_code`: revisar con AST los `.py` y el `auto_map` de repositorios que requieren codigo remoto, identificando imports peligrosos sin necesidad de ejecutar el modelo.
- Deteccion de caracteres invisibles en model cards y configuraciones: util para equipos que publican o redistribuyen modelos y quieren auditar que no se han introducido caracteres Unicode TAG, bidi o de anchura cero en ficheros JSON o README.
- Integracion en revisiones de pull request de un mirror interno de modelos: el informe en Markdown o JSON, vinculado al commit y a los hashes LFS, sirve como evidencia auditable de la revision de seguridad de cada version.
- Formacion y concienciacion en seguridad de cadena de suministro de IA: mostrar en talleres como una plantilla Jinja o un pickle pueden alterar el comportamiento del modelo o ejecutar codigo al cargar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor menciona unicamente una calibracion de falsos positivos: primero medida sobre 25 modelos populares y despues ajustada con informes de 6.846 repositorios populares y 6.656 repositorios riesgosos (documentada en `docs/olcum.md`), pero no se proporcionan cifras de precision, recall ni F1 en la informacion disponible.

## Requisitos de hardware

- Al no ser un modelo de lenguaje, no requiere GPU para funcionar; el analisis es principalmente de red (peticiones HTTP range) y de CPU.
- Memoria RAM: no disponible de forma explicita; el clasificador B30 en ONNX cuantizado ocupa 641 MB en disco y se descarga a la cache de Hugging Face en el primer escaneo. Con `--ml-fp32` el consumo de memoria aumenta respecto a la version cuantizada.
- GPU recomendadas: no aplica; el pipeline no esta pensado para GPU.
- Cabe en cualquier equipo de desarrollo con Python y acceso a red; no se requieren GPU de consumo ni aceleradores.
- Opciones de despliegue: instalacion via `pip` (`pip install "tuuf-llm-scanner[ml] @ git+https://github.com/0qqY/tuuf-llm-scanner@v0.1.0"` o `pip install -e ".[ml]"` desde fuente), con wheel y sdist disponibles en las releases de GitHub y en `dist/` del repositorio de Hugging Face.
- Latencia y throughput: no disponibles. El autor advierte que en Windows el entorno virtual debe instalarse en una ruta corta porque la DLL de `onnxruntime` falla con rutas largas (MAX_PATH).
- El modelo auxiliar B30 es gated: requiere solicitar acceso en su pagina de Hugging Face y autenticarse con `HF_TOKEN` o `hf auth login`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye herramientas comparables ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Version 0.1.0 en desarrollo: solo estan implementados los modulos M1-M4; la capa LLM y el modulo M5 (diferencia de pesos frente al modelo base) no existen todavia.
- La deteccion se basa en patrones y en un clasificador; el propio autor indica que la herramienta nunca declara un repositorio "limpio" y que el resultado "no se ha encontrado nada con los metodos conocidos" no garantiza ausencia de riesgos.
- Los falsos positivos y falsos negativos no estan cuantificados en la informacion disponible; la calibracion se ha hecho sobre un conjunto concreto de repositorios populares y riesgosos, por lo que el comportamiento en otros dominios puede diferir.
- El modo `--ml auto` puede degradar silenciosamente a solo patrones si el clasificador B30 no se carga (se avisa al inicio del informe, pero el escaneo continua).
- El clasificador B30 esta gated y requiere aprobacion manual de acceso; sin el, la cobertura se reduce al analisis por patrones.
- No se ejecuta `unpickle` ni el codigo de los `.py` analizados: el analisis es estatico y puede no detectar cargas utiles ofuscadas de forma dinamica.
- La documentacion y los mensajes de la herramienta estan en turco; no se documenta soporte multiidioma.
- En Windows hay un problema conocido con rutas largas (MAX_PATH) al cargar la DLL de `onnxruntime`.
- Licencia Apache-2.0: permisiva para uso comercial, pero conviene revisar el fichero `LICENSE` del repositorio para confirmar los terminos exactos y las obligaciones de atribucion.
- El repositorio de Hugging Face se describe como copia de la version 0.1.0; la fuente principal de desarrollo es el repositorio de GitHub `github.com/0qqY/tuuf-llm-scanner`, por lo que conviene verificar la version y los cambios en GitHub.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OrhanOztas/tuuf-llm-scanner
- Codigo fuente y releases en GitHub: https://github.com/0qqY/tuuf-llm-scanner
- Releases (wheel, sdist y SHA256): https://github.com/0qqY/tuuf-llm-scanner/releases
- Directorio `dist/` en Hugging Face: https://huggingface.co/OrhanOztas/tuuf-llm-scanner/tree/main/dist
- Modelo auxiliar B30 (gated): https://huggingface.co/OrhanOztas/tuuf-mcp-firewall
- Documentacion de medicion de falsos positivos: `docs/olcum.md` (en el repositorio de GitHub)
- Documentacion de diseno y siguientes pasos: `docs/tasarim.md` (en el repositorio de GitHub)
