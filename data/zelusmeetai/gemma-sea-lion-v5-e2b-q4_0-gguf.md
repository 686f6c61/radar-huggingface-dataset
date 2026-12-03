# zelusmeetai/Gemma-SEA-LION-v5-E2B-Q4_0-GGUF

## Resumen

Gemma-SEA-LION-v5-E2B-Q4_0-GGUF es una cuantizacion en formato GGUF del modelo aisingapore/Gemma-SEA-LION-v5-E2B, un ajuste de AI Singapore sobre google/gemma-4-E2B-it. El modelo original es un transformer de tipo Gemma 4 orientado a conversacion y generacion de texto, adaptado al sudeste asiatico (SEA-LION) y publicado bajo licencia MIT. Esta version concreta la mantiene el usuario zelusmeetai y no introduce ningun cambio de pesos mas alla de la cuantizacion.

La particularidad de esta publicacion es que fuerza todos los tensores a Q4_0 puro (sin K-quants), porque el backend Qualcomm Hexagon de llama.cpp para NPUs solo admite Q4_0 y Q8_0. De este modo, el modelo puede ejecutarse en hardware on-device con aceleracion NPU, algo que las versiones oficiales (Q4_K_M, Q6_K, Q8_0, F16) no permiten. El fichero pesa 2.852.121.568 bytes (unos 2,9 GB) e incluye 4.647.450.147 parametros totales segun los safetensors del modelo base.

Es relevante para desarrolladores que quieran desplegar un modelo conversacional de ~4,6 mil millones de parametros en dispositivos con NPU Hexagon o en entornos llama.cpp de bajos recursos, aceptando una ligera perdida de precision frente a Q4_K_M a cambio de compatibilidad con el backend NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 4.647.450.147 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 puro (token_embd en Q8_0, per_layer_token_embd y pesos de bloque en Q4_0, norms en F32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (fichero Gemma-SEA-LION-v5-E2B-Q4_0.gguf, 2.852.121.568 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de la familia Gemma 4, en su variante E2B, ajustado por AI Singapore como parte de la linea SEA-LION v5 y con punto de partida en google/gemma-4-E2B-it. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se especifican innovaciones de atencion o decodificacion mas alla de lo propio de la familia Gemma 4.

Esta publicacion no reentrena ni modifica pesos: parte del fichero F16 oficial (aisingapore/Gemma-SEA-LION-v5-E2B-GGUF en el commit 159dcc2fe2b9d998339dd36fc5721abe2f28c3a5) y lo cuantiza con llama-quantize de llama.cpp release b12359 usando `--pure`, `--token-embedding-type q8_0` y `--tensor-type per_layer_token_embd=q4_0`. No se empleo imatrix, por lo que la precision es algo inferior a Q4_K_M de tamano similar. La vision queda fuera: no se incluye el proyector mmproj, que debe tomarse del repositorio oficial si se necesitan imagenes.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y respuesta en formato de chat, heredado del ajuste instruccional del modelo base.
- Capacidad de vision solo si se anade el mmproj oficial; esta publicacion es exclusivamente texto.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el modelo base pertenece a la iniciativa SEA-LION, orientada al sudeste asiatico, pero no se listan idiomas concretos.
- Modo thinking explicito: no disponible en la informacion proporcionada.
- Ejecucion on-device con backend Qualcomm Hexagon de llama.cpp gracias al formato Q4_0/Q8_0.

## Casos de uso

- Asistente conversacional on-device: el modelo puede ejecutarse en un dispositivo con NPU Hexagon mediante llama.cpp, usando el fichero Q4_0 como unico formato compatible con ese backend, lo que permite un chatbot local sin conexion.
- Despliegue en movil o edge con recursos limitados: con 2,9 GB de pesos, encaja en dispositivos con 4 GB o mas de memoria disponible y ofrece una alternativa a modelos mayores que no caben en el presupuesto de memoria.
- Prototipado rapido en llama.cpp: `llama-cli -m Gemma-SEA-LION-v5-E2B-Q4_0.gguf -cnv` arranca un modo conversacional sin infraestructura adicional, util para pruebas de concepto y demos.
- Generacion de texto en castellano o en idiomas del sudeste asiatico: al no listarse idiomas, conviene validar empiricamente la calidad por idioma antes de usarlo en produccion; el modelo base esta orientado a SEA.
- Integracion en pipelines de CI/CD para pruebas de regresion de prompts: el tamano reducido permite ejecutar comprobaciones de calidad de respuestas en runners con CPU o GPU modesta.
- Base para experimentos de cuantizacion y benchmarking: sirve para comparar Q4_0 puro frente a Q4_K_M del repositorio oficial en tareas concretas y medir el impacto de la perdida de precision.
- Chat de soporte interno con contexto moderado: util si se valida previamente la longitud de contexto real del modelo base, ya que este dato no se publica en la ficha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3 GB para los pesos Q4_0 mas overhead de contexto y cache KV; el fichero ocupa 2,85 GB.
- GPU recomendadas: no se especifican en la informacion; el objetivo declarado es el backend NPU Qualcomm Hexagon. En GPU convencional funciona cualquier tarjeta con 4 GB o mas de VRAM mediante llama.cpp.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (por ejemplo, GTX 1650, RTX 3050, RTX 4060), asi como en CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), backend Hexagon para NPU Qualcomm; otros runners (Ollama, vLLM, TGI) no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-SEA-LION-v5-E2B-Q4_0 (esta ficha) | 4.647.450.147 | no disponible | Q4_0 puro | MIT | Hugging Face (zelusmeetai) |
| aisingapore/Gemma-SEA-LION-v5-E2B-GGUF (oficial) | 4.647.450.147 | no disponible | Q4_K_M, Q6_K, Q8_0, F16 | MIT | Hugging Face (AI Singapore) |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (Google) |

La diferencia practica frente al GGUF oficial es el formato: el oficial no ofrece Q4_0 puro y, por tanto, no es compatible con el backend Hexagon. Frente al modelo base de Google, esta version incorpora el ajuste de AI Singapore para SEA-LION.

## Limitaciones y advertencias

- Precision inferior a Q4_K_M: el autor advierte que Q4_0 puro suele ser algo menos preciso que Q4_K_M a tamano similar, y no se uso imatrix.
- Solo texto: no incluye el proyector de vision; para imagenes hay que descargar el mmproj oficial.
- Idiomas no declarados: no se listan idiomas soportados, por lo que la calidad multilingue debe validarse antes de usarla en produccion.
- Contexto desconocido: no se publica la longitud de contexto, lo que impide planificar conversaciones largas con garantias.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones publicadas en esta ficha que lo cuantifiquen.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Licencia MIT: permite uso comercial, pero el credito del modelo corresponde a AI Singapore y Google; esta publicacion solo cambia la cuantizacion.
- Repositorio de terceros: mantenido por zelusmeetai, no por AI Singapore, con 262 descargas y 0 likes en el momento de la consulta; conviene verificar el SHA-256 del fichero antes de desplegarlo.

## Enlaces

- Repositorio de esta cuantizacion: https://huggingface.co/zelusmeetai/Gemma-SEA-LION-v5-E2B-Q4_0-GGUF
- Modelo base: https://huggingface.co/aisingapore/Gemma-SEA-LION-v5-E2B
- GGUF oficial: https://huggingface.co/aisingapore/Gemma-SEA-LION-v5-E2B-GGUF
- Modelo original de Google: https://huggingface.co/google/gemma-4-E2B-it
- AI Singapore / SEA-LION: https://sea-lion.ai
