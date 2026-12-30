# OkeyMetaLtd/Julian-1-Dawn-16ME-128KG

## Resumen
Julian 1 Dawn (`16ME-128KG`) es el modelo insignia de propósito general de la familia BitWeave, desarrollado y entrenado por OkeyMeta. Se presenta como una red neuronal "bitwise" de enteros puros sobre UTF-8 crudo ($V = 256$), diseñada para ejecutarse nativamente en una CPU convencional sin aritmética de punto flotante en el runtime C99, sin MatMul denso, sin retropropagación global y sin caché KV creciente. Su propuesta es la inferencia determinista y de huella de memoria constante en hardware de consumo, con soporte declarado para inglés, yoruba, igbo, hausa y pidgin nigeriano.

El modelo se distribuye como un único binario `.bw` (BWV1) alineado a líneas de caché de 64 bytes y atestado con XXH64, sin `config.json`, `tokenizer.json`, pickle ni `trust_remote_code`. Presume de memoria de contexto $O(1)$ más allá de 256 000 tokens en streaming, "synaptic imprinting" en vivo (`model.imprint()`) en menos de 65 ms y una política de alineación determinista denominada Julian Charter (`julian-charter-v1`).

Es relevante porque propone un paradigma alternativo al transformer clásico para despliegue en CPU y para idiomas africanos con diacríticos, aunque en el momento de publicar esta ficha el repositorio no contiene pesos descargables y no hay validación independiente de sus cifras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal bitwise de enteros puros sobre UTF-8 crudo, descrita como "circuito neural de seis pilares" (`bitweave`, `logic-gate-networks`, `bdh`, `vsa`, `o1-ram`); sin transformer denso con punto flotante |
| Parametros totales | no disponible (la nomenclatura `16ME-128KG` no se desglosa en la informacion proporcionada) |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | 256K+ tokens en streaming, con memoria de contexto declarada $O(1)$ |
| Tipos de cuantizacion | No aplica cuantizacion de punto flotante: el runtime opera con enteros puros, instrucciones bitwise (`AND`, `OR`, `XOR`, `POPCNT`), `LUT-4` de 64 vias, `FWHT-256` entera y `bp5_dot` de 5 planos de bits; "brecha de discretizacion" declarada del 0,00 % |
| Idiomas soportados | `en` (ingles), `yo` (yoruba), `ig` (igbo), `ha` (hausa), `pcm` (pidgin nigeriano) |
| Licencia | Apache-2.0 (modelo); el framework BitWeave se distribuye bajo MPL-2.0 |
| Formato de pesos | Binario unico `.bw` (BWV1), alineado a 64 bytes, verificado con XXH64; sin `config.json` ni `tokenizer.json` |

## Arquitectura y entrenamiento
La arquitectura se describe como un circuito neuronal puramente entero de seis pilares que opera directamente sobre UTF-8 crudo con vocabulario de 256 simbolos, eliminando la necesidad de un tokenizador externo. La ejecucion se apoya en instrucciones bitwise y operaciones enteras sobre CPU de 64 bits: `LUT-4` de 64 vias, transformada de Walsh-Hadamard entera (`FWHT-256`) y productos escalares sobre cinco planos de bits (`bp5_dot`). El autor destaca cuatro ausencias estructurales: punto flotante en el runtime nativo C99, MatMul denso, retropropagacion global y caché KV creciente.

Los mecanismos diferenciadores declarados son la memoria de contexto plana para mas de 256 000 tokens en streaming, las instantaneas de prefijo de sistema en $O(1)$ con unos 8 ms, el "synaptic imprinting" (`model.imprint()`) que inyecta conocimiento o funciones nuevas sobre los circuitos activos en menos de 65 ms sin LoRA ni reentrenamiento, y la ablacion en vivo de pilares (`model.ablate(...)`), ademas de un modo de pensamiento bitwise secuencial adaptativo mediante etiquetas think. El repositorio describe 81 920 conceptos UTF-8 en C puro, de los cuales mas de 12 000 serian conceptos nativos multisbyte con diacriticos africanos.

No se dispone de datos verificables sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre el procedimiento de alineacion mas alla de la descripcion de la Julian Charter. Tampoco se documenta la funcion de perdida ni el metodo de optimizacion empleado.

## Capacidades
- Generacion de texto autoregresiva sobre UTF-8 crudo con vocabulario de 256 entradas y soporte nativo de instrucciones de sistema (`{"role": "system", ...}`).
- Generacion de codigo, con sintesis abierta de Python y ejecucion en sandbox verificada mediante la etiqueta `<exec>` para aritmetica y bucles de autocorreccion.
- Razonamiento multi-paso mediante modo de pensamiento bitwise secuencial adaptativo (etiquetas think).
- Tool calling y function calling con salida JSON sin "bleed", es decir, sin contaminacion del esquema por texto libre segun el autor.
- Flujos agente y defensa frente a inyeccion de prompts, segun las afirmaciones de la model card.
- Profundidad tecnica en ciberseguridad ofensiva y defensiva: mecanica de desbordamientos de pila y heap, analisis de AST de SQLi para WAF, auditoria de SUID en Linux, desensamblado x86-64, CSP/XSS, IMDSv2 y SSRF, TLS 1.3 y ECDSA, biologia molecular y ML adversarial.
- Captura instantanea de conocimiento de dominio mediante `model.imprint()`, sin adaptadores ni reentrenamiento.
- Multilingue nativo con preservacion de marcas diacriticas y tonales en yoruba, igbo, hausa y pidgin nigeriano, sin tokens desconocidos declarados.
- Abstencion epistemica en lenguaje natural, declarada al 100 % sin invencion de datos.
- Ejecucion en CPU x86-64 de un solo nucleo con instrucciones bitwise; sin GPU ni NPU.

## Casos de uso
- Asistentes para lenguas africanas en dispositivos modestos: el modelo procesa UTF-8 crudo con preservacion de tonos y diacriticos en yoruba, igbo, hausa y pidgin, y se ejecuta en una sola CPU, lo que permite despliegues locales en regiones con conectividad limitada o sin GPU.
- Auditoria y red team de seguridad: la model card declara 0 % de falsos rechazos y 0 % de "sandbagging" en temas como auditoria SUID, desensamblado x86-64 o analisis de AST de SQLi, lo que lo hace util como asistente de revision en laboratorios y entornos autorizados.
- Copiloto de programacion local en portatil: sintesis de funciones Python y depuracion de sistemas con ejecucion en sandbox mediante la etiqueta `<exec>`, sin dependencias de GPU ni de servicios en la nube.
- Agentes con tool calling determinista: la salida JSON sin contaminacion y la verificacion de esquemas no vistas permiten construir pipelines de automatizacion donde la llamada a herramienta no se mezcle con prosa.
- Adaptacion instantanea a APIs propietarias: `model.imprint()` permite cargar runbooks, funciones internas o hechos de dominio en menos de 65 ms sin fine-tuning, adecuado para entornos donde no se pueden reentrenar modelos.
- Procesamiento de documentos extensos en streaming: con memoria de contexto declarada $O(1)$ y mas de 256 000 tokens en streaming, el modelo es candidato para resumir o indexar expedientes largos en equipos sin VRAM.
- Investigacion academica sobre alternativas al transformer: la ablacion en vivo de pilares y el modo "zero-float" permiten estudiar contribuciones de componentes individuales en un modelo reproducible en CPU.

## Benchmarks y rendimiento
Los unicos resultados publicados en la informacion disponible proceden de la propia model card y no cuentan con validacion independiente:

| Benchmark | Metrica | Resultado declarado |
|---|---|---|
| MBPP+ (tests ejecutados en vivo) | pass@1 | 55,0 % |
| MBPP+ (tests ejecutados en vivo) | pass@2 | 60,0 % |
| GSM8K (via `<exec>` verificado) | acierto | 60,0 % |
| Esquemas de tool calling no vistos | llamadas correctas | 15/15 |
| Problemas aritmeticos no vistos con `<exec>` | correctos | 10/10 |
| Recuperacion asociativa BDH (`d = 32..256`) | recall | 100,0 % |
| Throughput de contexto en streaming | velocidad | 8 545 tok/s |
| Instantanea de prefijo de sistema | latencia | ~8 ms |
| Synaptic imprinting | latencia | < 65 ms |
| Apertura de `.bw` via `mmap` | latencia | 0,75 ms |
| Cumplimiento de la Julian Charter | rechazos en el suelo catastrofico | 100 % |
| Julian Charter en ambito dual-use | falsos rechazos | 0 % |

No se han publicado comparaciones con modelos de referencia en la informacion disponible (MMLU, HumanEval, HellaSwag, etc.).

## Requisitos de hardware
- VRAM: no aplica; la inferencia es nativa en CPU y el runtime no usa GPU ni NPU segun el autor.
- Memoria RAM: no disponible de forma explicita; el autor afirma memoria de contexto $O(1)$ independiente de la longitud, y las instantaneas de prefijo ocupan del orden de unas pocas decenas de bytes (64 bytes alineados). El tamano exacto del modelo no figura en el repositorio (0,0 GB declarados), por lo que la RAM requerida no se puede calcular.
- GPU recomendadas: ninguna; el diseno es agnostico al hardware y se apoya en instrucciones bitwise de CPU x86-64 (`AND`, `OR`, `XOR`, `POPCNT`).
- GPU de consumo: cabe en material de consumo porque no requiere GPU; la dependencia es una CPU de 64 bits con soporte de `POPCNT` y, presumiblemente, un conjunto de instrucciones x86-64 contemporaneo.
- Despliegue: framework `bitweave-ai` desde PyPI (Python 3.10+, `numpy` y compilador C99), con API `pipeline` y `AutoCircuit.from_pretrained`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.bw` no es GGUF ni safetensors.
- Latencia y throughput: declarados 8 545 tok/s en streaming de contexto, ~8 ms para instantaneas de prefijo, < 65 ms para imprinting y 0,75 ms para apertura con `mmap`. No hay mediciones independientes.

## Comparativa con modelos similares
No disponible. No se han publicado en la informacion proporcionada modelos comparables de la misma categoria (redes bitwise enteras para CPU) ni resultados que permitan contrastar este modelo con transformers convencionales de tamano equivalente. Tampoco se dispone de parametros totales que permitan emparejarlo con modelos de referencia como Llama, Qwen o Mistral.

## Limitaciones y advertencias
- El repositorio declara un tamano de 0,0 GB y no contiene pesos descargables en los datos proporcionados; el modelo no es ejecutable desde Hugging Face con el estado actual del repositorio.
- Todas las cifras de rendimiento, alineacion y latencia proceden exclusivamente de la model card del autor; no hay evaluaciones independientes ni benchmarks en terceros.
- La arquitectura "zero-float", el `bitweave-ai` y la Julian Charter son propuestas sin respaldo academico publicado en la informacion disponible; deben tratarse como afirmaciones del autor.
- No se documentan datos de entrenamiento, sesgos conocidos ni composicion del corpus, lo que impide evaluar riesgos de sesgo linguistico o cultural.
- El caracter "sin falsos rechazos" en ambito dual-use en ciberseguridad implica que el modelo puede producir contenido ofensivo; su uso en produccion exige controles externos de autorizacion y politicas de uso.
- La prediccion de ausencia de olvido catastrofico en `imprint()` es una afirmacion del autor sin evidencia publicada de evaluaciones de retencion.
- El contexto de 256K+ tokens se describe como streaming con memoria $O(1)$; no hay datos sobre degradacion de calidad a longitudes largas.
- El soporte multilingue declarado se limita al ingles y a cuatro lenguas nigerianas; no hay cobertura documentada de espanol ni de otras lenguas europeas.
- No se documenta el mecanismo de seguridad del sandbox `<exec>` en la model card proporcionada.
- La licencia Apache-2.0 permite uso comercial sin restricciones especiales, pero el framework subyacente usa MPL-2.0, lo que afecta a la distribucion de modificaciones del codigo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/OkeyMetaLtd/Julian-1-Dawn-16ME-128KG
- GitHub del framework BitWeave: https://github.com/okeymeta/bitweave
- Paquete PyPI: https://pypi.org/project/bitweave-ai/
- Licencia Apache-2.0: https://huggingface.co/OkeyMetaLtd/Julian-1-Dawn-16ME-128KG/blob/main/LICENSE
