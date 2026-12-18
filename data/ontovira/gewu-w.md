# ontovira/Gewu-W

## Resumen

Gewu-W (Gewu-Weierstrass) es un modelo especializado en matematicas desarrollado por OntoVira Team, orientado a la refutacion de conjeturas matematicas y a la construccion explicita de contraejemplos. Se obtiene mediante post-entrenamiento a partir de DeepSeek-V4.1-Flash-1017, un modelo base con una ventana de contexto de 1M tokens, sobre trayectorias de investigacion matematica de frontera recogidas dentro del arnes Codex.

El modelo combina razonamiento de largo alcance con verificacion programatica mediante ejecucion de comandos en terminal (por ejemplo, comprobacion de identidades algebraicas con SymPy), lo que le permite cerrar el bucle entre propuesta de conjetura, reduccion de la misma y validacion computacional del contraejemplo. Su nombre rinde homenaje a Karl Weierstrass y a su funcion continua en todo punto y no diferenciable en ningun punto, uno de los contraejemplos mas celebres de la historia del analisis.

Es relevante porque el modelo reporta mejoras sustanciales en la particion Hard de Gewu Conjecture Bench (Best@4 de 83,33%, +25 puntos porcentuales) y generaliza a benchmarks de competicion (MathArena APEX 2025) y de computacion cientifica (SciCode-Verified) sin solapamiento de problemas con el entrenamiento. La licencia MIT y el soporte en SGLang facilitan su uso en investigacion y produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | deepseek_v41 (transformer, segun el tag de arquitectura del repositorio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | 8-bit, FP8 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 510,3 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1017 |
| Pipeline | image-text-to-text |
| Motores de inferencia soportados | SGLang (version con soporte para deepseek_v41, p. ej. v0.5.21-cu130 o superior) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base DeepSeek-V4.1-Flash-1017, identificada en el repositorio con el tag deepseek_v41, y mantiene su ventana de contexto de 1M tokens. No se detalla en la informacion disponible si se trata de un transformer denso o de una mezcla de expertos, ni el numero de parametros totales o activos.

El post-entrenamiento se realizo sobre trayectorias de investigacion matematica de frontera recogidas dentro del arnes Codex, que capturan el ciclo completo de investigacion: revision de literatura, reduccion de proposiciones, construccion de contraejemplos candidatos y verificacion programatica mediante ejecucion de herramientas de terminal. Las estadisticas de trayectoria muestran un esfuerzo adaptativo: en conjeturas dificiles el modelo ejecuta un 18,2% mas de comandos de terminal y un 26,2% mas de llamadas de busqueda, mientras que en conjeturas de dificultad media converge un 55,7% mas rapido. El modelo expone un modo de razonamiento configurable mediante el parametro reasoning_effort (recomendado en "max" para tareas matematicas y uso agentico).

## Capacidades

- Razonamiento matematico avanzado y refutacion de conjeturas con construccion explicita de contraejemplos.
- Generacion de scripts de verificacion y ejecucion de comandos en terminal (verificacion algebraica con SymPy, entre otras).
- Uso agentico de herramientas (tool calling y function calling), con parsers automaticos de razonamiento y de llamadas a herramientas en SGLang.
- Razonamiento multi-paso de largo alcance sobre contexto de 1M tokens (LongBench v2: 69,53%).
- Comprension de imagen y texto (pipeline image-text-to-text).
- Modo de razonamiento ampliado (reasoning_effort, hasta "max").
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Refutacion automatica de conjeturas en investigacion matematica: el modelo recibe el enunciado de una conjetura, propone reducciones, construye un contraejemplo explicito y genera un script de verificacion que se ejecuta en terminal para validar todos los hipotesis, aprovechando el bucle cerrado de verificacion programatica.
- Asistente de investigacion en analisis y algebra: con 1M tokens de contexto puede ingerir articulos, notas y borradores completos y razonar sobre ellos para localizar contraejemplos a lemas propuestos, algo adecuado por la ventana de contexto extendida y el entrenamiento en trayectorias de investigacion.
- Generacion y verificacion de codigo cientifico: en tareas de computacion cientifica (SciCode-Verified, 89,06% Avg@1) el modelo escribe codigo numerico y lo valida mediante ejecucion, lo que resulta util en pipelines de prototipado cientifico.
- Agentes autonomos de demostracion y refutacion: integrado en un arnes tipo Codex con llamadas a herramientas, el modelo puede planificar busquedas, ejecutar comandos y converger de forma adaptativa, con mayor esfuerzo en problemas dificiles.
- Evaluacion y revision de resultados matematicos en produccion editorial o academica: el modelo puede comprobar afirmaciones de manuscritos y generar contraejemplos cuando una proposicion es falsa, con scripts reproducibles como evidencia.
- Preparacion de problemas de competicion matematica: con resultados de 100% Best@4 en MathArena APEX 2025, es adecuado para generar y verificar soluciones y contraejemplos en entornos de entrenamiento o evaluacion.
- Analisis de documentacion tecnica con imagenes: al soportar entrada image-text-to-text, puede extraer y razonar sobre formulas o diagramas presentes en articulos y notas.

## Benchmarks y rendimiento

Todas las evaluaciones se realizaron con reasoning_effort="max". Avg@1 es la precision media en 4 ejecuciones independientes por problema y Best@4 es la fraccion de problemas resueltos al menos una vez en 4 ejecuciones.

| Benchmark | Dimension | Gewu-W Avg@1 | Gewu-W Best@4 | Ganancia destacada |
|---|---|---:|---:|---|
| Gewu Conjecture Bench (Hard, 12) | Refutacion de conjeturas y contraejemplos | 41,67% | 83,33% | +25,00 pp en Best@4 |
| MathArena APEX 2025 | Matematicas de competicion | 77,08% | 100,00% | +10,42 pp en Avg@1 |
| SciCode-Verified | Computacion cientifica | 89,06% | no disponible | +5,47 pp en Avg@1; 94,43% de sub-pasos superados |
| LongBench v2 | Comprension de contexto largo | 69,53% | no disponible | Consistente con el modelo base |

En la particion Hard de Gewu Conjecture Bench, Gewu-W alcanza 83,33% (10/12) en Best@4, frente a 50,00% (6/12) de Qwen 4 Max y 100,00% de GPT-6.1 Sol, reduciendo la brecha con este ultimo a 2 problemas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa 510,3 GB en pesos safetensors en 8-bit/FP8, por lo que la inferencia requiere agregacion de memoria en multiples GPU.
- GPU recomendadas: el ejemplo oficial de despliegue usa SGLang con --tp-size 8, lo que implica 8 GPU de gama alta (clase H100 o superior) para servir el modelo completo.
- GPU de consumo: no cabe en GPU de consumo individual (RTX 4090, etc.) con los pesos publicados; se requiere hardware de centro de datos o agregacion multi-GPU.
- Opciones de despliegue: SGLang (soporte oficial para deepseek_v41, version v0.5.21-cu130 o superior) con API compatible con OpenAI; no se documentan otras opciones como vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. El ejemplo oficial configura max_tokens de 65536 y razonamiento en modo "max", lo que implica respuestas largas y coste computacional elevado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Gewu Conjecture Bench Hard (Best@4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gewu-W | no disponible | 1M | 83,33% (10/12) | MIT | Hugging Face (ontovira/Gewu-W) |
| Qwen 4 Max | no disponible | no disponible | 50,00% (6/12) | no disponible | no disponible |
| GPT-6.1 Sol | no disponible | no disponible | 100,00% | Propietaria | API propietaria |
| DeepSeek-V4.1-Flash-1017 (base) | no disponible | 1M | no disponible | no disponible | Hugging Face (deepseek-ai) |

La comparativa se limita a los datos publicados en la model card; no hay informacion sobre parametros, contexto ni licencia de los modelos de referencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado principalmente en ingles y en dominios matematicos, su comportamiento fuera de ese ambito puede degradarse.
- Riesgo de alucinacion: como todo modelo generativo, puede producir demostraciones o contraejemplos plausibles pero incorrectos; la model card recomienda verificacion programatica en terminal, por lo que en produccion debe mantenerse el bucle de validacion.
- Limitaciones de idioma: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo base DeepSeek-V4.1-Flash-1017 puede tener condiciones propias que deben revisarse antes de uso comercial.
- Requisitos de despliegue: el tamano del repositorio (510,3 GB) y la necesidad de tensor parallelism con 8 GPU hacen inviable el despliegue en hardware de consumo.
- Dependencia de versiones: requiere una version de SGLang con soporte para deepseek_v41 y --trust-remote-code, lo que anade requisitos de mantenimiento.
- Ambito de especializacion: el modelo esta especializado en matematicas y verificacion programatica; su uso como asistente general no esta evaluado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ontovira/Gewu-W
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio de SGLang (motor de inferencia recomendado): https://github.com/sgl-project/sglang
