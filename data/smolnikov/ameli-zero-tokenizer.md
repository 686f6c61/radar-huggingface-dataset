# smolnikov/Ameli-Zero-Tokenizer

## Resumen

Ameli-Zero-Tokenizer es un tokenizador Byte-Level BPE de 49.152 tokens desarrollado por Smolnikov Research como componente del ecosistema de modelos fundacionales Ameli-Zero (que incluye Ameli-Zero-1B v0.1 y Ameli-Zero-3B-A0.8B v0.1, este último MoE). No es un modelo de lenguaje en si, sino el vocabulario que convierte texto en secuencias de enteros para dichos modelos.

Su diseno prioriza el multilingues con enfasis en turco tatari (escritura cirilica) y ruso, manteniendo una paridad razonable en ingles, codigo y matematicas. El vocabulario de 49.152 entradas (384 x 128) esta pensado para caber en enteros sin signo de 16 bits (`uint16`-safe), lo que simplifica el almacenamiento de IDs en pipelines de entrenamiento e inferencia.

La relevancia actual reside en su evaluacion comparativa de fertilidad: con la misma ventana de contexto, el tokenizador produce entre 2,47 y 4,89 veces menos tokens que GPT-2-50K en tatari, y un 26,8% menos que Qwen3-151K en ruso, lo que se traduce directamente en menor coste computacional y mayor contexto efectivo para lenguas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador Byte-Level BPE (no es un modelo neuronal) |
| Parametros totales | No aplica (tokenizador); vocabulario de 49.152 tokens |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (determinada por el modelo que lo use) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Ruso, tatari (cirilico) e ingles; el corpus incluye codigo y matematicas |
| Licencia | Apache-2.0 |
| Formato de pesos | `tokenizer.json` (libreria `tokenizers` de Hugging Face) |

## Arquitectura y entrenamiento

El tokenizador emplea Byte-Level BPE con `normalizer=None` y un pre-tokenizador `ByteLevel` que garantiza cobertura sin perdidas de cualquier secuencia de bytes (fallback a nivel de byte). El vocabulario base es de 49.152 entradas, un tamano compatible con `uint16`, con 32 tokens especiales reservados en los indices 0..31.

El corpus de entrenamiento comprende 250 MB en UTF-8 con la siguiente composicion: ruso (32%), ingles (22%), codigo (20%), tatari en cirilico (18%, sobremuestreado deliberadamente para morfologia aglutinante de tipo turquico) y matematicas (8%). Incluye un split explicito de digitos individuales mediante `\p{N}` para tokenizar aritmetica de forma limpia (por ejemplo, "2026" se convierte en 4 tokens). Los 32 tokens especiales incluyen marcadores de fin de texto, de chat (`im_start`/`im_end`), de relleno, de razonamiento (etiquetas think) y de llamadas a herramientas (`tool_call`, `tool_response`), lo que indica que el tokenizador esta preparado para modelos conversacionales con soporte de agentes.

El SHA-256 de `tokenizer.json` es `878f395ab91b6eebd5d31b17eb3490e8158c5194f894684d62d9598009b6042e`.

## Capacidades

- Tokenizacion sin perdidas a nivel de byte para cualquier entrada UTF-8.
- Cobertura equilibrada de ruso, ingles, codigo y matematicas, con alto rendimiento en tatari cirilico.
- Tokenizacion limpia de numeros mediante separacion explicita de digitos individuales, adecuada para tareas aritmeticas.
- Tokens especiales para conversacion multi-turno, razonamiento (etiquetas think) y llamadas a herramientas (`tool_call`, `tool_response`).
- IDs compatibles con `uint16`, lo que reduce el ancho de las secuencias en entrenamiento e inferencia.
- No es un modelo generativo: no produce texto, razonamiento ni codigo por si mismo; esas capacidades dependen del modelo Ameli-Zero al que acompane.

## Casos de uso

- Entrenamiento de modelos Ameli-Zero-1B y Ameli-Zero-3B-A0.8B: es el tokenizador oficial de la familia, por lo que cualquier modelo que siga esos checkpoints debe usar exactamente este vocabulario para mantener la coherencia de IDs.
- Procesamiento de texto en tatari: con 4,169 caracteres por token en tatari frente a 1,685 de Qwen3-151K, reduce el numero de tokens por documento y permite cubrir textos mas largos dentro de la misma ventana de contexto.
- Aplicaciones bilingues ruso-espanol/ingles: la cobertura equilibrada de ruso (3,967 caracteres/token) e ingles (4,347) hace viable construir sistemas que atiendan documentacion tecnica en ambos idiomas con un unico vocabulario.
- Analisis de codigo y matematicas: la inclusion de separacion de digitos y una cuota del 20% de codigo en el corpus facilita pipelines de evaluacion sobre expresiones aritmeticas y fragmentos de codigo sin fragmentar excesivamente los numeros.
- Sistemas conversacionales con agentes: los tokens `tool_call`, `tool_response`, `im_start` e `im_end` permiten estructurar conversaciones multi-turno y trazas de razonamiento sin introducir tokens artificiales fuera del vocabulario.
- Investigacion comparativa de tokenizadores: la model card publica una evaluacion de fertilidad sobre 2.000 documentos (1.744 en tatari), util como referencia metodologica para comparar vocabularios en lenguas de bajos recursos.
- Reduccion de coste de inferencia en produccion: al generar menos tokens por caracter en ruso y tatari, disminuye el coste por peticion y el uso de memoria de la KV cache en modelos que lo integren.

## Benchmarks y rendimiento

La model card publica una evaluacion de fertilidad cruzada entre tokenizadores sobre 2.000 documentos retenidos (1.744 en tatari). Se muestran caracteres por token (`chars/tok`) y bytes por token (`bytes/tok`):

| Dominio | Ameli-Zero 49K (chars/tok / bytes/tok) | Qwen3-151K | GPT-2-50K | Ganancia frente a Qwen3-151K | Ganancia frente a GPT-2-50K |
|---|---|---|---|---|---|
| Tatari | 4,169 / 7,613 | 1,685 / 3,077 | 0,852 / 1,556 | 2,47x menos tokens (-59,6%) | 4,89x menos tokens (-79,6%) |
| Ruso | 3,967 / 7,171 | 2,905 / 5,251 | 0,942 / 1,704 | 1,37x menos tokens (-26,8%) | 4,21x menos tokens (-76,3%) |
| Ingles | 4,347 / 4,363 | 4,656 / 4,673 | 4,641 / 4,658 | 93,4% de paridad | 93,7% de paridad |
| Codigo | 4,203 / 4,219 | 4,499 / 4,517 | 4,352 / 4,369 | 93,4% de paridad | 96,6% de paridad |
| Matematicas | 3,318 / 3,351 | 3,360 / 3,394 | 3,338 / 3,371 | 98,8% de paridad | 99,4% de paridad |

No se han publicado resultados de benchmarks de modelos generativos (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el artefacto es un tokenizador.

## Requisitos de hardware

- No requiere GPU: es un tokenizador BPE basado en la libreria `tokenizers` (Rust), ejecutable en CPU.
- Uso de memoria estimado: decenas de MB para cargar `tokenizer.json`; no se dispone de una cifra exacta.
- Cabe en cualquier hardware, desde un portatil hasta un servidor de inferencia.
- Opciones de despliegue: libreria `tokenizers` de Hugging Face (Python), `transformers`, `vLLM`, `llama.cpp` u Ollama cuando se integre en el modelo correspondiente.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ameli-Zero-Tokenizer | 49.152 | Ruso, tatari, ingles, codigo, matematicas | Apache-2.0 | Hugging Face (smolnikov/Ameli-Zero-Tokenizer) |
| GPT-2-50K | 50.257 | Ingles principalmente | MIT (derivado) | Hugging Face (openai-community/gpt2) |
| Qwen3-151K | ~151.000 | Multilingue amplio (incluye chino e ingles) | Apache-2.0 (segun familia Qwen3) | Hugging Face (familia Qwen3) |

Comparativa centrada en fertilidad: Ameli-Zero-Tokenizer supera a GPT-2-50K en tatari (4,89x menos tokens) y ruso (4,21x), y supera a Qwen3-151K en tatari (2,47x) y ruso (1,37x), manteniendo paridad en ingles (93,4%), codigo (93,4%) y matematicas (98,8%). No se dispone de datos comparativos de disponibilidad en produccion ni de latencias para el tokenizador.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni resuelve tareas por si mismo; su calidad depende del modelo Ameli-Zero que lo integre.
- Sesgo de dominio: el corpus esta sesgado hacia ruso, ingles y tatari; el rendimiento en otros idiomas (por ejemplo, espanol o chino) no esta documentado y probablemente sea inferior al de tokenizadores multilingues mas amplios.
- El sobremuestreo deliberado de tatari (18%) puede reducir la eficiencia en otros idiomas no incluidos en el corpus.
- La ventana de contexto y la calidad de generacion no son propiedades del tokenizador; deben evaluarse en los modelos Ameli-Zero concretos.
- Riesgo de alucinacion: no aplica directamente, pero al estar vinculado a modelos fundacionales, las advertencias de alucinacion corresponden al modelo generativo, no al tokenizador.
- Licencia Apache-2.0: uso comercial permitido con las obligaciones de atribucion y aviso correspondiente.
- La ausencia de benchmarks de modelos generativos y de datos de latencia limita la evaluacion end-to-end; solo se dispone de la metrica de fertilidad.
- Version preliminar (v0.1) y creado el 27 de diciembre de 2026; el ecosistema Ameli-Zero se encuentra en fase inicial, por lo que la compatibilidad con herramientas de terceros no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/smolnikov/Ameli-Zero-Tokenizer
- Repositorio y script de entrenamiento: https://github.com/smolnikov-k/ameli-zero
