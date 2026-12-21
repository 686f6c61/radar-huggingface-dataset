# oneiron-dev/Muse-Glimmer-1.5-30B-SoloSpec-GGUF

## Resumen

Muse-Glimmer-1.5-30B-SoloSpec-GGUF es un adaptador LoRA en formato GGUF (F16) publicado por oneiron-dev que actúa como drafter de autospeculación para el modelo base meta-models/Muse-Glimmer-1.5-30B, cuantizado en INT4 (Q4_K). Implementa el método SoloSpec de NVIDIA, en el que un único modelo realiza tanto el borrador como la verificación, eliminando la necesidad de un modelo draft separado. El adaptador se entrena contra el target INT4 de Meta y está pensado para acelerar la decodificación autoregresiva en llama.cpp con backend CUDA.

El repositorio no contiene el modelo completo, sino el contenedor LoRA (117,5 millones de parámetros de pesos, 0,2 GB de tamaño de repo) junto con un parche y un runner parcheado para llama.cpp b13171, ya que el llama.cpp estándar no soporta todavía SoloSpec de forma nativa. En la evaluación del autor sobre RTX 4090 con 120 prompts emparejados de IFEval, HumanEval y GSM8K, el adaptador alcanza 93,911 tokens/s frente a 54,422 tokens/s del modo autoregresivo plano, lo que supone una aceleración de 1,7256×.

Su relevancia radica en que demuestra una vía práctica de decodificación especulativa sin modelo draft adicional sobre un modelo de 30B en una GPU de consumo, aunque requiere un runner parcheado y no está exento de diferencias greedy respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer (adaptador drafter para decodificación especulativa SoloSpec); el modelo base es meta-models/Muse-Glimmer-1.5-30B |
| Parametros totales | 117.571.584 (pesos del adaptador LoRA; el modelo base tiene 30B según su nombre) |
| Parametros activos | No aplica (no es MoE); el adaptador opera sobre 12 filas bidireccionales de borrador |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador en F16 GGUF (general.file_type=1); el target emparejado es INT4 Q4_K |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (el modelo base tiene sus propios términos) |
| Formato de pesos | GGUF (contenedor LoRA: general.type=adapter, adapter.type=lora) |

## Arquitectura y entrenamiento

El adaptador implementa SoloSpec, un método de decodificación especulativa en el que el propio modelo genera borradores y los verifica en la misma pasada, sin un modelo draft independiente. El LoRA tiene ancho 12, se aplica a las proyecciones q/k/v/o con rango 64 y alpha 128, y corresponde al paso de entrenamiento 1800. En inferencia, solo las 12 filas bidireccionales de borrador usan el adaptador; las 8 filas causales de verificación y las 4 filas hermanas independientes permanecen sin adaptar. La configuración usa 24 filas empaquetadas por ronda, sin soft carry (carry_k=0) y sin P′, con el token de máscara registrado en los metadatos del GGUF.

El entrenamiento se realizó contra el target INT4 de Meta (Muse-Glimmer-1.5-30B-INT4). El repositorio incluye el parche p5-onepass.patch y el script build_4090.sh para compilar llama.cpp b13171 con CUDA sm89, además del runner native_4090.py. El autor advierte explícitamente de que no se debe fusionar el adaptador en el target y de que el llama.cpp estándar aplica el LoRA a todos los tokens con --lora, produciendo salidas incorrectas y sin drafting.

## Capacidades

- Aceleración de la generación de texto mediante decodificación especulativa autosuficiente (One-Pass SoloSpec) sobre el modelo base Muse-Glimmer-1.5-30B.
- Generación de borradores y verificación en una sola pasada, con 2,3573 tokens emitidos de media por ronda de verificación.
- Compatibilidad con el runner parcheado native_4090.py y con llama.cpp b13171 compilado con CUDA.
- Ejecución en GPU de consumo (RTX 4090, sm89) según la evaluación del autor.
- No se declaran capacidades propias de tool calling, agentes, visión, audio ni modo de razonamiento; dependen del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Aceleración de inferencia en producción sobre RTX 4090: el adaptador eleva el throughput de 54,422 a 93,911 tokens/s en el benchmark del autor, útil para servir el modelo base en entornos con una sola GPU de consumo.
- Generación de código asistida: en el subconjunto HumanEval el autor reporta 113,49 tokens/s frente a 54,24 tokens/s (2,0924×), adecuado para autocompletado o generación de funciones en IDE con baja latencia.
- Razonamiento matemático paso a paso: en GSM8K se alcanzan 118,94 tokens/s frente a 54,34 tokens/s (2,1886×), lo que reduce el tiempo de respuesta en cadenas de razonamiento largas.
- Seguimiento de instrucciones con salidas largas: en IFEval el adaptador logra 86,09 tokens/s frente a 54,49 tokens/s (1,5801×) en 80 prompts, útil para tareas de formato estructurado.
- Evaluación comparativa de técnicas de decodificación especulativa: el repositorio incluye datos emparejados ABBA/BAAB, hash de panel y seal de código, lo que permite reproducir y contrastar SoloSpec frente a DFlash-2 o AR plano.
- Investigación en decodificación especulativa sin modelo draft: sirve como referencia reproducible para estudiar el equilibrio entre aceleración y fidelidad greedy (89/120 diferencias raw frente a AR plano).
- Despliegue experimental en pipelines de llama.cpp: con el parche y el runner incluidos, se puede integrar en entornos de prueba que ya usen llama.cpp b13171 con CUDA.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre NVIDIA GeForce RTX 4090, 120 prompts emparejados de IFEval, HumanEval y GSM8K, hasta 256 IDs cada uno, cuatro bloques ABBA/BAAB:

| Metrica | Valor |
|---|---|
| Generated tokens/s (One-Pass SoloSpec) | 93,911 |
| Generated tokens/s (Plain AR) | 54,422 |
| Speedup vs Plain AR | 1,7256× (IC 95% bootstrap: [1,6908, 1,7632]×) |
| Mean emitted tokens per round | 2,3573 |
| A/A spread | 0,0133% |

Desglose por subconjunto:

| Subset | Prompts | Wins | Plain AR tok/s | One-Pass tok/s | Speedup |
|---|---:|---:|---:|---:|---:|
| GSM8K | 20 | 20 | 54,34 | 118,94 | 2,1886× |
| HumanEval | 20 | 20 | 54,24 | 113,49 | 2,0924× |
| IFEval | 80 | 80 | 54,49 | 86,09 | 1,5801× |

Comparador separado Meta stock DFlash-2 (modelo draft separado, no emparejado): 117,71 tok/s con 87/120 diferencias greedy raw frente a AR plano. El adaptador presenta 89/120 diferencias greedy raw frente a AR plano, 0 diferencias de repetición en One-Pass y 0 en AR plano. El autor indica que no es token-idéntico y que la comprobación de casi-empate (rank ≤5 dentro de 0,25 nats) no prueba ausencia de pérdida ni equivalencia tras la primera diferencia. No hay afirmaciones de precisión por tarea, igualdad entre dispositivos ni muestreo con temperatura.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador ocupa 0,2 GB y el target emparejado es INT4 Q4_K de un modelo de 30B, por lo que la VRAM dominante la determina el target.
- GPU recomendada por el autor: NVIDIA GeForce RTX 4090 (CUDA sm89), única configuración evaluada.
- Cabe en GPU de consumo: sí, según la evaluación en RTX 4090; no se aportan datos para otras GPU de consumo.
- Opciones de despliegue: llama.cpp b13171 parcheado con p5-onepass.patch y build_4090.sh, más el runner native_4090.py. No compatible con llama-server/llama-cli estándar ni con vLLM, SGLang, mlx-lm u oMLX (sin soporte nativo SoloSpec según el autor).
- Latencia y throughput: 93,911 tokens/s en One-Pass SoloSpec frente a 54,422 tokens/s en AR plano sobre RTX 4090 (datos del autor).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-SoloSpec-GGUF | LoRA drafter SoloSpec (GGUF) | 117,5 M (adaptador) | No disponible | 93,911 tok/s; 1,7256× vs AR | Apache-2.0 | Hugging Face (oneiron-dev) |
| Meta stock DFlash-2 | Draft model separado | No disponible | No disponible | 117,71 tok/s (comparador no emparejado) | No disponible | Mencionado en la model card |
| Plain AR sobre Muse-Glimmer-1.5-30B INT4 | Decodificación autoregresiva estándar | 30B (target) | No disponible | 54,422 tok/s | Términos del modelo base | Target en meta-models |

No se dispone de datos de otros drafters SoloSpec comparables en la información proporcionada.

## Limitaciones y advertencias

- Requiere un runner parcheado: llama.cpp estándar no soporta SoloSpec; usar --lora aplica el adaptador a todos los tokens y produce salidas incorrectas sin drafting.
- No es token-idéntico al modelo base: 89/120 diferencias greedy raw frente a AR plano; la comprobación de casi-empate no garantiza ausencia de pérdida ni equivalencia tras la primera diferencia.
- No se declaran afirmaciones de precisión por tarea, igualdad entre dispositivos ni muestreo con temperatura.
- Nunca fusionar el adaptador en el target, según el aviso del autor.
- El modelo base no está incluido y sus términos aplican por separado; la licencia Apache-2.0 cubre el adaptador.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Limitaciones de contexto o idioma: no disponibles.
- Solo se ha evaluado en RTX 4090 con CUDA sm89; no hay datos de otras GPU ni de otros backends.
- Verificar SHA256SUMS localmente antes del uso; el autor proporciona hashes del target y del panel de evaluación.
- El soporte nativo upstream de SoloSpec no existía en llama.cpp, mlx-lm, oMLX, vLLM ni SGLang según la revisión del autor; conviene recheck antes de instalar.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Muse-Glimmer-1.5-30B-SoloSpec-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Target INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Target GGUF emparejado: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/tree/916bf4e6737f6e99751310a7d4c569f21da516aa
- llama.cpp b13171: https://github.com/ggml-org/llama.cpp/tree/88405c1afe4557e6e90e078650d94d61a3a568aa
- SoloSpec (NVIDIA): https://github.com/NVlabs/SoloSpec
- llama.cpp: https://github.com/ggml-org/llama.cpp
- mlx-lm: https://github.com/ml-explore/mlx-lm
- oMLX: https://github.com/jundot/omlx
- vLLM: https://github.com/vllm-project/vllm
- SGLang: https://github.com/sgl-project/sglang
