# TBnasa123/vox-model

## Resumen

Vox es un modelo derivado de LiquidAI/LFM3-1.7B, afinado por TBnasa123 para convertir peticiones en ingles o turco en una unica accion JSON destinada al control de escritorio. El modelo actua como capa de decision local: no ejecuta comandos, sino que elige un nombre de accion y sus argumentos, y el runtime anfitrion (CLI Vox) valida y ejecuta el comando correspondiente mediante arrays argv definidos en ficheros JSON locales.

La propuesta es deliberadamente estrecha: salida estructurada, sin cadenas de shell, sin dependencia de la nube ni claves de API. El artefacto publicado es un GGUF Q4_K_M de aproximadamente 1,1 GB, cuantizado con imatrix calibrada sobre 1.200 ejemplos de entrenamiento, pensado para ejecutarse bajo demanda con llama-server.

Su relevancia actual radica en el patron de "modelo de decision local": un modelo pequeno (1,73 mil millones de parametros) que sustituye a heuristicas o a un LLM remoto para tareas de enrutamiento y seleccion de acciones, con contrato de salida fijo y verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de LiquidAI/LFM3-1.7B (detalle interno no disponible) |
| Parametros totales | 1.728.801.600 (1,73 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 512 tokens usados por Vox; el modelo base soporta un contexto mayor (valor exacto no disponible) |
| Tipos de cuantizacion | Q4_K_M con imatrix (unico fichero publicado) |
| Idiomas soportados | Ingles (en) y turco (tr) |
| Licencia | LFM Open License v1.0 (lfm1.0, license: other) |
| Formato de pesos | GGUF (fichero LFM3-1.7B-vox-q4_k_m.gguf, 1.099.627.360 bytes) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B y se ha obtenido mediante un merge de LoRA sobre 14.284 ejemplos de pares peticion/accion en ingles y turco, durante 3 epocas. No se especifica en la informacion disponible la arquitectura interna del modelo base (tipo de atencion, capas, dimensiones), ni si hubo fases de RLHF o DPO adicionales.

La innovacion practica no esta en la arquitectura sino en el contrato de salida: el modelo emite exactamente un objeto JSON con la forma `{"action":"<name>","args":{...}}` o `{"action":"none"}`. Los nombres de accion y parametros son siempre en ingles, se exportan mediante `vox --list`, y anadir una accion nueva no requiere reentrenar el modelo. La cuantizacion Q4_K_M emplea una imatrix calibrada con 1.200 ejemplos del propio conjunto de entrenamiento de Vox. La inferencia recomendada usa decodificacion greedy (temperatura 0), limite de unos 64 tokens de salida y thinking desactivado mediante `enable_thinking: false` en los kwargs de la plantilla de chat, para garantizar JSON consistente.

## Capacidades

- Generacion de texto orientada a enrutamiento de acciones, con salida JSON estricta.
- Soporte de tool use / function calling en forma de seleccion de accion y parametros.
- Comprension de peticiones en ingles y turco.
- Capacidad de responder `{"action":"none"}` cuando ninguna accion del conjunto encaja con la peticion.
- Integracion con llama.cpp y llama-server (`--jinja` para plantilla de chat).
- No ejecuta comandos ni cadenas de shell: la ejecucion queda en manos del host.
- No se documentan capacidades de vision, audio, matematicas avanzadas ni razonamiento general fuera del contrato de acciones.

## Casos de uso

- Control de escritorio por voz o texto: el modelo recibe una peticion como "set the volume to 30" y devuelve la accion y argumentos; el dock GTK4 de Vox lo ejecuta localmente, con dictado opcional mediante whisper.cpp.
- Automatizacion de accesos rapidos en Linux: apertura de aplicaciones, URLs, gestion de ventanas y espacios de trabajo, con validacion previa en el CLI antes de lanzar el comando argv.
- Asistentes de accesibilidad: personas con dificultad para manejar el escritorio pueden dictar ordenes en turco o ingles y el modelo las traduce a acciones concretas sin salir del equipo.
- Gestion de tareas cotidianas: volumen y multimedia, brillo, bloqueo y apagado, portapapeles, temporizadores, alarmas, notas y busqueda web, todas ellas dentro del conjunto de 22 acciones portables que incluye el runtime.
- Enrutamiento en pipelines de agentes locales: el modelo actua como clasificador de intencion de baja latencia que decide que herramienta invocar antes de delegar en un modelo mayor.
- Extension con acciones propias: un usuario puede anadir acciones locales en `~/.config/vox/actions/` sin reentrenar, usando el modelo como selector generico sobre el nuevo contrato.
- Prototipado de interfaces de voz offline: al caber en 1,1 GB y no requerir red, sirve para demos y entornos aislados donde no se permite enviar datos a la nube.

## Benchmarks y rendimiento

Evaluacion del autor sobre dos conjuntos de test internos del contrato de acciones Vox, con el prompt de runtime, decodificacion greedy. "Action" cuenta peticiones con nombre de accion correcto; "full" exige tambien parametros correctos.

| Conjunto | Peticiones | Action | Full |
|---|---:|---:|---:|
| Turco | 154 | 147 (95,5 %) | 142 (92,2 %) |
| Ingles | 140 | 138 (98,6 %) | 137 (97,9 %) |

El propio autor advierte de que son conjuntos pequenos y dentro del dominio del contrato Vox, no un benchmark de razonamiento general. No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M ocupa unos 1,1 GB; con overhead de contexto de 512 tokens y buffers de llama.cpp, la inferencia cabe holgadamente en menos de 2 GB de VRAM o incluso en CPU.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente; tambien funciona en CPU. No se requieren A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna (GTX 1050 Ti, RTX 3060, RTX 4090, etc.), y en equipos sin GPU dedicada.
- Opciones de despliegue: llama.cpp / llama-server (comando documentado con `-c 512 -ngl 99 --jinja -t 4`), y el CLI y dock de Vox que lo invocan bajo demanda.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el diseno apunta a inferencia bajo demanda con salidas de unos 64 tokens y temperatura 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vox (TBnasa123/vox-model) | 1,73 B | 512 tokens en Vox (base mayor) | Control de escritorio, salida JSON | LFM 1.0 | GGUF en Hugging Face |
| LiquidAI/LFM3-1.7B | 1,73 B | mayor que 512 (valor no disponible) | Modelo base generalista | LFM 1.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens (segun documentacion publica del modelo) | Instrucciones generales, multilingue | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Llama 3.2 1B Instruct | 1,2 B | 128.000 tokens (segun documentacion publica del modelo) | Instrucciones generales, tool calling | Llama 3.2 Community License | Hugging Face, GGUF, Ollama |

Vox sacrifica generalidad y contexto amplio a cambio de un contrato de salida muy estricto y de un runtime especifico; los modelos generalistas de tamano similar ofrecen mas contexto y cobertura de tareas, pero no garantizan JSON de accion ni vienen acompanados de un ejecutor validado.

## Limitaciones y advertencias

- Dominio muy restringido: solo cubre el conjunto de acciones Vox; fuera de ese contrato la salida carece de utilidad.
- Solo ingles y turco; no hay soporte documentado para castellano ni otros idiomas.
- Contexto efectivo de 512 tokens en el uso previsto; peticiones largas o con mucho historial pueden truncarse.
- Riesgo de alucinacion de nombres de accion o parametros: el host debe validar siempre contra `vox --list` antes de ejecutar.
- Los benchmarks publicados son internos, pequenos (154 y 140 peticiones) y de dominio; no extrapolables a otros usos.
- Licencia LFM Open License v1.0 (license: other): es necesario revisar el texto incluido en el repositorio antes de uso comercial.
- El modelo no ejecuta comandos por si mismo; la seguridad depende del runtime anfitrion y de los ficheros JSON de acciones.
- No se documentan sesgos especificos, pero al estar afinado sobre un conjunto reducido de ejemplos puede heredar sesgos del modelo base y del dataset de afinado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TBnasa123/vox-model
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio Vox (CLI y dock): https://github.com/TBnasa/vox
- Releases de Vox: https://github.com/TBnasa/vox/releases
- Script de instalacion del modelo: https://raw.githubusercontent.com/TBnasa/vox/main/scripts/install-model.sh
