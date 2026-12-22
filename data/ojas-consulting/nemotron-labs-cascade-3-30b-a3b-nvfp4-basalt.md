# ojas-consulting/Nemotron-Labs-Cascade-3-30B-A3B-NVFP4-Basalt

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-NVFP4-Basalt es un paquete de pesos cuantizados en formato NVFP4 para el motor de inferencia Basalt, creado por el usuario ojas-consulting a partir de los pesos oficiales en BF16 de nvidia/Nemotron-Labs-Cascade-3-30B-A3B (revision 69f8b672dd1512d2c3025183798d2276ef400c52). Se trata de una conversion comunitaria no oficial, ni revisada ni respaldada por NVIDIA ni por el proyecto Basalt, publicada como experimental el 22 de diciembre de 2026.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con arquitectura Nemotron H, 30.000 millones de parametros totales y 3.000 millones activos por token (30B-A3B). La conversion reduce los expertos enrutados a NVFP4 (redondeo unico desde BF16, sin datos de calibracion), mantiene proyecciones Mamba-2, atencion, experto compartido y salida en Q8_0, embeddings en BF16 y normas, constantes Mamba-2, convoluciones y routers en F32. El resultado es un unico fichero `.basalt` de 20.035.550.581 bytes (unos 20 GB).

Su relevancia es limitada y muy experimental: el paquete no carga en ninguna version oficial de Basalt y requiere compilar desde el codigo fuente del pull request #2338 (abierto y sin fusionar en el momento de su creacion). El propio autor advierte de que el tool calling es poco fiable, la calidad no esta contrastada frente al modelo BF16 de NVIDIA y las pruebas se limitaron a un PC con Windows y una RTX 5060 Ti de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Nemotron H), con capas Mamba-2 y atencion |
| Parametros totales | 30B (aproximado, segun el nombre del modelo) |
| Parametros activos | 3B (aproximado, segun el nombre del modelo) |
| Longitud de contexto | Hasta 262.144 tokens configurados en el ejemplo de `basalt_config.json`; no probado por encima de ~48.000 tokens |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q8_0 (Mamba-2, atencion, experto compartido, salida), BF16 (embeddings), F32 (normas, constantes Mamba-2, convoluciones, routers) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW License Agreement 1.1 (hereda la de NVIDIA) |
| Formato de pesos | `.basalt` (fichero unico de 20.035.550.581 bytes, SHA-256 `4fe4a0cd94e1b4dbbd5a016eb34b3a8f19a11a1853ab62b609404fd6d70ea063`) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Nemotron H de NVIDIA, un diseno hibrido que combina capas Mamba-2 (modelo de espacio de estados) con capas de atencion, organizado como Mixture-of-Experts con 23 capas de expertos y 5.888 matrices de expertos en total. El checkpoint original esta en BF16 y la conversion a NVFP4 se realizo directamente desde esos pesos oficiales, sin cuantizacion de terceros ni datos de calibracion: los expertos enrutados se redondearon una sola vez desde BF16.

El proceso de verificacion del autor comparo los 355 tensores no-expertos contra la fuente BF16, con un error relativo maximo del 0,66% en los tensores Q8_0, y muestreo 138 de las 5.888 matrices de expertos en las 23 capas, con un error relativo medio del 8,1% y maximo del 8,1%. El convertidor emite avisos de overflow procedentes de bloques de pesos cercanos a cero (por debajo de ~1e-36), que se comprobaron y decodifican exactamente a cero. No hay informacion disponible sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si el modelo base recibio RLHF o DPO.

## Capacidades

- Generacion de texto en modo conversacional, con modo de razonamiento (etiquetas think) activado por defecto; NVIDIA recomienda temperature 1.0 y top_p 0.95.
- Capacidad de razonamiento y codigo segun el modelo base, aunque el autor de la conversion no probo ninguna de las dos cosas en este paquete.
- Tool calling / function calling: soportado por el modelo base, pero el autor reporta que es poco fiable en este paquete (en dos tareas de agente se hicieron 348 y 373 llamadas a herramientas cuando se necesitaban unas diez, con una misma llamada repetida 331 veces).
- Razonamiento multi-paso y uso como agente: no recomendado en este paquete por el comportamiento observado en tool calling.
- Procesamiento de prompts largos: se probo lectura de un prompt de 45.000 tokens a 579 tokens/s (79 s) y cuatro preguntas sobre un log de 45.000 tokens con 4 aciertos, a unos 4 minutos por pregunta.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales: no se documentan vision ni audio.

## Casos de uso

- Evaluacion experimental de cuantizacion NVFP4 en arquitecturas MoE hibridas Mamba-2/atencion: util para investigadores que quieran medir el impacto del redondeo NVFP4 sin calibracion sobre los expertos enrutados frente al checkpoint BF16 de NVIDIA.
- Pruebas de motores de inferencia alternativos: sirve para validar el soporte de Nemotron H en Basalt (pull request #2338) en un entorno controlado, comparando tiempos de carga (~30 s), velocidad de escritura (~35 tokens/s con prompts cortos) y consumo de memoria.
- Analisis de documentos largos en modo lectura: con prompts de hasta ~48.000 tokens probados, el paquete puede responder preguntas sobre logs o documentos extensos, aunque con latencias de varios minutos por consulta.
- Banco de pruebas de fiabilidad de tool calling: el comportamiento anómalo observado (cientos de llamadas redundantes) lo convierte en un caso de estudio para depurar el bucle de agentes y la interaccion entre cuantizacion y decodificacion.
- Prototipado local en GPU Blackwell de gama consumer: el autor lo ejecuto en una RTX 5060 Ti de 16 GB con los expertos en RAM del sistema (~17 GB), lo que permite experimentar con un MoE de 30B en hardware domestico.
- Generacion de texto offline sin requisitos de produccion: para tareas de escritura o resumen donde no se necesite fiabilidad estricta ni integracion con herramientas que modifiquen estado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks formales en la informacion disponible. El autor reporta mediciones informales en un PC con Windows, RTX 5060 Ti 16 GB, Xeon Gold 6138 y 384 GB de RAM:

| Medicion | Resultado |
|---|---|
| Tiempo de carga | 30 s |
| Escritura con prompts cortos | ~35 tokens/s |
| Escritura tras prompt de 45.000 tokens | ~21-24 tokens/s |
| Lectura de prompt de 45.000 tokens | 579 tokens/s (79 s) |
| 40 preguntas factuales cortas, thinking off, una pasada | 33 correctas |
| 4 preguntas sobre log de 45.000 tokens, una pasada | 4 correctas, ~4 min cada una |
| 2 tareas de agente con herramientas, una pasada | 1 correcta, 1 incorrecta; 348 y 373 llamadas a herramientas (13 y 223 distintas) |

El autor advierte de que son conjuntos pequenos e informales, no benchmarks, y que el modelo BF16 no se ejecuto en ellos. La prueba se detuvo manualmente durante la tercera tarea de agente y no se probaron razonamiento ni codigo.

## Requisitos de hardware

- VRAM: el fichero pesa 20 GB; los expertos (~17 GB) se mantienen en RAM del sistema con copias en la tarjeta donde caben. En una RTX 5060 Ti de 16 GB funciono con carga parcial de expertos en GPU.
- GPU recomendadas: NVIDIA Blackwell obligatoria (requisito de Basalt para todos sus modelos); el autor solo probo una RTX 5060 Ti 16 GB. No hay datos de A100, H100 ni RTX 4090.
- GPU consumer: si cabe en una RTX 5060 Ti de 16 GB con expertos en RAM del sistema; no hay datos de otras consumer.
- Despliegue: exclusivamente Basalt compilado desde el commit `81e901abddfbd09eb6fe7fd82a84f9c17d1dfa7c` del pull request #2338; no compatible con vLLM, llama.cpp, Ollama ni TGI. El propio autor recomienda usar los pesos originales de NVIDIA con vLLM o un build GGUF con llama.cpp para algo fiable.
- Limitaciones del motor: una GPU y una conversacion a la vez, sin cache de prompt (cada peticion que no continua la anterior relee todo el prompt) y sin soporte de penalizaciones de repeticion.
- Latencia y throughput: ~35 tokens/s con prompts cortos, ~21-24 tokens/s tras 45.000 tokens de contexto, 579 tokens/s de lectura de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-NVFP4-Basalt (este) | 30B totales / 3B activos | Hasta 262.144 configurados; probado hasta ~48.000 | NVFP4 + Q8_0 + BF16 + F32 | OpenMDW 1.1 | Solo con Basalt compilado desde PR #2338 |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (BF16 original) | 30B totales / 3B activos | No disponible en esta ficha | BF16 | OpenMDW 1.1 | Pesos oficiales; recomendado con vLLM |
| Build GGUF de Nemotron-Labs-Cascade-3-30B-A3B | 30B totales / 3B activos | No disponible en esta ficha | GGUF (no especificado) | OpenMDW 1.1 | Recomendado por el autor con llama.cpp |

No hay datos de rendimiento comparativo entre este paquete y el BF16 original; el autor indica explicitamente que la calidad no esta establecida y que las puntuaciones publicadas por NVIDIA corresponden al modelo original, no a esta conversion.

## Limitaciones y advertencias

- Paquete experimental: no carga en ninguna version oficial de Basalt; requiere compilar desde el pull request #2338, abierto y sin fusionar en el momento de su creacion. Si el formato cambia antes de la fusion, habra que reconstruirlo.
- Tool calling poco fiable: en dos tareas de agente se observaron cientos de llamadas redundantes (una misma llamada repetida 331 veces). No se sabe si la causa es el modelo, el redondeo a 4 bits o el codigo no fusionado del motor. No conectar a herramientas que modifiquen estado (pagos, borrados, despliegues).
- Calidad no contrastada: no se ha comparado con el modelo BF16 de NVIDIA en ningun benchmark.
- Pruebas muy limitadas: un solo PC con Windows, una RTX 5060 Ti de 16 GB, pruebas detenidas antes de tiempo; razonamiento y codigo no se probaron.
- Rendimiento bajo: lento con prompts largos (~21-24 tokens/s tras 45.000 tokens) y sin cache de prompt.
- Restricciones del motor: una GPU y una conversacion a la vez, GPU Blackwell obligatoria, penalizaciones de repeticion rechazadas.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; el autor remite a las notas de sesgo, explicabilidad, privacidad y seguridad de NVIDIA incluidas en `nvidia-original/`.
- Licencia: OpenMDW 1.1 heredada de NVIDIA; el paquete se ofrece tal cual, sin garantia. No hay informacion sobre restricciones adicionales para uso comercial mas alla de lo que establezca dicha licencia.
- Idiomas soportados: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ojas-consulting/Nemotron-Labs-Cascade-3-30B-A3B-NVFP4-Basalt
- Modelo base oficial: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Pull request con soporte Nemotron: https://github.com/jesdga95/basalt/pull/2338
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
