# nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4 es la variante cuantizada en NVFP4 del modelo Dory2.0-4B de NVIDIA, un modelo de lenguaje de aproximadamente 4.000 millones de parametros construido sobre una arquitectura hibrida de atencion y Gated Delta Product (GDP) con recursion elastica en espacio latente. Su rasgo diferencial es que reutiliza un bloque compartido de 24 capas que se aplica entre una y cuatro veces por token, de modo que el coste de computo por token puede ajustarse en inferencia sin cambiar de checkpoint ni anadir parametros.

El modelo esta pensado para razonamiento general con una huella de memoria reducida: segun la model card, con cuatro bucles alcanza los mejores resultados de su comparativa en tarea como τ³-Banking, AIME25, AIME26, IMO-AnswerBench y AA-LCR frente a modelos como Qwen3.5 4B y 9B, Gemma4 12B y 26B-A4B, o Qwen3.6 35B-A3B. Ademas incorpora decodificacion autoespeculativa (el mismo checkpoint borrador a un bucle y verifica a mas bucles) y cache KV de ultimo bucle, que mantiene la memoria de atencion al nivel de un solo bucle.

Esta publicacion concreta almacena los pesos en NVFP4 y MXFP8 de forma mixta por matriz, con activaciones en BF16, lo que reduce el repositorio a 3,5 GB. Se distribuye bajo licencia OpenMDW 1.1 y esta etiquetado unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida de atencion y Gated Delta Product (GDP) con recursion elastica en espacio latente (bloque compartido de 24 capas aplicado k veces, k de 1 a 4) |
| Parametros totales | 4B segun model card (3.055.869.248 parametros en los pesos del Hub) |
| Parametros activos | No es MoE; el bloque compartido se reejecuta, no se selecciona por enrutado |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | NVFP4 y MXFP8 mixtos por matriz, activaciones BF16; existe tambien version BF16 y GGUF |
| Idiomas soportados | Ingles |
| Licencia | OpenMDW 1.1 (openmdw.ai/license/1-1/) |
| Formato de pesos | Safetensors (repo de 3,5 GB), libreria transformers; hay formatos BF16 y GGUF en otras publicaciones |

## Arquitectura y entrenamiento

La arquitectura descrita en la model card encadena un embedding de tokens, un bloque de entrada de 14 capas, un bloque compartido de 24 capas que se ejecuta k veces (k entre 1 y 4, elegido por peticion), un bloque de salida de 14 capas y la cabeza LM. En cada bucle se suma de nuevo la salida del bloque de entrada y se inyecta una condicion de bucle que codifica su posicion y el presupuesto de bucles, lo que permite que el mismo juego de pesos opere con distintos niveles de computo. La arquitectura combina atencion con capas GDP (Gated Delta Product), un mecanismo de estado recurrente de la familia delta.

El entrenamiento emplea los datasets publicados por NVIDIA `nvidia/nemotron-pre-training-datasets` y `nvidia/nemotron-post-training-v3`. La model card no detalla el numero de tokens, la composicion exacta del corpus ni si se aplico RLHF o DPO, y las fechas de corte de los datos aparecen como TODO en el texto de la card. Si se documenta el metodo de "Elastic Latent Recurrence" en el paper asociado (arXiv 2610.12582), orientado a que un unico modelo sirva para varios presupuestos de computo mediante el numero de bucles.

## Capacidades

- Generacion de texto y razonamiento de proposito general en ingles, con modo de razonamiento en espacio latente: los bucles adicionales anaden computo sin alargar necesariamente la salida.
- Razonamiento matematico y de competicion (AIME25, AIME26, IMO-AnswerBench en la comparativa del autor).
- Razonamiento de codigo y tareas de ingenieria de software tipo SWE-bench Verified.
- Uso de herramientas y tareas de agente evaluadas en τ³-Banking.
- Contexto largo de hasta 256K tokens, evaluado con AA-LCR.
- Decodificacion autoespeculativa: el propio checkpoint genera borradores con un bucle y los verifica con mas bucles.
- Cache KV de ultimo bucle para mantener el consumo de memoria de atencion constante respecto al numero de bucles.
- Ajuste del presupuesto de computo por peticion (k de 1 a 4) sin cambiar de modelo.
- Multilingue: solo ingles segun la model card.

## Casos de uso

- Razonamiento matematico y cientifico de competicion: con k=4 el modelo eleva AIME25 de 74,8 a 94,6 segun el autor, por lo que sirve para resolver problemas formales en entornos sin GPU de gran tamano.
- Agentes de codigo en produccion: SWE-bench Verified pasa de 47,1 a 65,5 al aumentar bucles; el modelo puede actuar como agente que parchea repositorios y ejecuta pasos multi-turno con tool calling.
- Atencion al cliente y asistentes conversacionales en ingles: la ventana de 256K tokens permite mantener historiales extensos y documentos de referencia completos en una sola peticion.
- Procesado de documentos largos y analisis de contratos o informes: el contexto de 256K y la evaluacion AA-LCR indican capacidad de razonamiento sobre contextos extensos.
- Enrutado con presupuesto variable en un servidor: las peticiones faciles se atienden con k=1 y las dificiles con k=2 o k=4 usando el mismo checkpoint, lo que simplifica el despliegue y reduce el coste por tarea resuelta (la card afirma que a dos bucles el coste por tarea resuelta baja en la mayoria de benchmarks respecto a un bucle).
- Inferencia en el borde o en GPU de consumo: el formato NVFP4 reduce el repositorio a 3,5 GB, lo que permite desplegar el modelo en estaciones de trabajo con poca VRAM para tareas de razonamiento en ingles.
- Aceleracion de decodificacion sin modelo borrador: la decodificacion autoespeculativa permite servir el modelo en escenarios de baja concurrencia donde mantener un modelo borrador adicional no compensa.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa frente a Qwen3.5 4B, Qwen3.5 9B, Gemma4 12B, Gemma4 26B-A4B y Qwen3.6 35B-A3B, con resultados de Dory2.0-4B para k=1 a 4. Sin embargo, en la informacion proporcionada la tabla aparece truncada tras la cabecera y solo se ofrecen las cifras citadas en el texto de la card.

| Benchmark | Dory2.0-4B k=1 | Dory2.0-4B k=4 | Qwen3.5 4B | Qwen3.5 9B | Gemma4 12B | Gemma4 26B-A4B | Qwen3.6 35B-A3B |
|---|---|---|---|---|---|---|---|
| AIME25 | 74,8 | 94,6 | no disponible | no disponible | no disponible | no disponible | no disponible |
| SWE-bench Verified | 47,1 | 65,5 | no disponible | no disponible | no disponible | no disponible | no disponible |
| τ³-Banking | no disponible | mejor de la comparativa segun el autor | no disponible | no disponible | no disponible | no disponible | no disponible |
| AIME26 | no disponible | mejor de la comparativa segun el autor | no disponible | no disponible | no disponible | no disponible | no disponible |
| IMO-AnswerBench | no disponible | mejor de la comparativa segun el autor | no disponible | no disponible | no disponible | no disponible | no disponible |
| AA-LCR | no disponible | mejor de la comparativa segun el autor | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la informacion disponible cifras completas del resto de benchmarks ni resultados para los modelos comparados.

## Requisitos de hardware

- VRAM estimada en NVFP4: el repositorio ocupa 3,5 GB, de modo que los pesos caben en torno a 4 GB de memoria; habria que sumar activaciones BF16, cache KV y margen del runtime, no cuantificados en la informacion disponible.
- Variante BF16: al doble de precision sobre aproximadamente 3.000 millones de parametros en pesos, se situaria en el entorno de 6 a 7 GB solo para pesos; la model card no publica la cifra exacta.
- GPU de consumo: por tamano de pesos, el modelo NVFP4 es apto para GPU consumer con soporte de FP4; la informacion disponible no especifica modelos concretos ni requisitos minimos oficiales.
- GPU de centro de datos: no se indican recomendaciones oficiales (A100, H100 u otras) en la informacion proporcionada.
- Despliegue: la model card indica compatibilidad con la libreria transformers y la existencia de formatos GGUF (para llama.cpp u Ollama) y BF16; no se documenta soporte explicito de vLLM o TGI en la informacion disponible.
- Memoria de atencion: con la cache KV de ultimo bucle activada, el consumo de KV por capa de atencion recurrente se mantiene en el de un solo bucle sea cual sea k, lo que acota el crecimiento de memoria al aumentar bucles.
- Latencia y throughput: no se publican numeros de latencia ni tokens por segundo en la informacion disponible; el autor indica que a mas bucles aumenta el computo por token pero disminuye el numero de tokens generados en razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4 | 4B (arquitectura con bloque compartido reejecutado) | 256K | OpenMDW 1.1 | Hugging Face, formatos NVFP4, BF16 y GGUF |
| Qwen3.5 4B | 4B segun la comparativa del autor | no disponible | no disponible | no disponible en la informacion recibida |
| Gemma4 12B | 12B segun la comparativa del autor | no disponible | no disponible | no disponible en la informacion recibida |
| Qwen3.6 35B-A3B | 35B totales, 3B activos segun el nombre del modelo | no disponible | no disponible | no disponible en la informacion recibida |

La model card situa a Dory2.0-4B con k=4 por delante de estos modelos en τ³-Banking, AIME25, AIME26, IMO-AnswerBench y AA-LCR; las cifras concretas de los competidores no aparecen en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: la model card solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta evaluado ni garantizado.
- Riesgo de alucinacion: no se documentan tasas de alucinacion ni evaluaciones de factualidad en la informacion disponible.
- Sesgos: no se publica analisis de sesgos ni de seguridad en la informacion recibida.
- Datos de entrenamiento: las fechas de corte de preentrenamiento y postentrenamiento figuran como TODO en la card, y no se detalla composicion del dataset ni uso de RLHF o DPO.
- Licencia: OpenMDW 1.1 permite uso comercial segun la propia card ("ready for commercial or non-commercial use"), pero conviene revisar el texto completo de la licencia para obligaciones de atribucion y redistribucion.
- Precision: esta version usa NVFP4 y MXFP8 con activaciones BF16; la degradacion frente al modelo BF16 no se cuantifica en la informacion disponible.
- Presupuesto variable: los resultados validados corresponden a k entre 1 y 4; valores fuera de ese rango no estan documentados.
- Cache KV: la reduccion de memoria depende de activar la cache de ultimo bucle, que debe estar soportada por el runtime; no se detalla que frameworks la implementan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4
- Version BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Paper: https://arxiv.org/abs/2610.12582
- Blog de NVIDIA Research: https://research.nvidia.com/labs/nemotron/dory2.0/
- Pagina de desarrolladores de Nemotron: https://developer.nvidia.com/nemotron
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/ y https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Dataset de postentrenamiento: https://huggingface.co/datasets/nvidia/nemotron-post-training-v3
- Dataset de preentrenamiento: https://huggingface.co/datasets/nvidia/nemotron-pre-training-datasets
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
