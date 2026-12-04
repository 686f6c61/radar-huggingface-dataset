# UniversalMetricMismatch/DeepSeek-R1-Distill-Llama-8B-V-CORE-L1

## Resumen

DeepSeek-R1-Distill-Llama-8B-V-CORE-L1 es una cuantizacion del modelo deepseek-ai/DeepSeek-R1-Distill-Llama-8B publicada por el usuario UniversalMetricMismatch bajo el identificador `UniversalMetricMismatch/DeepSeek-R1-Distill-Llama-8B-V-CORE-L1`. Se trata, por tanto, de un derivado del destilado de razonamiento de DeepSeek sobre la arquitectura Llama, sometido a un proceso de compresion mediante el motor propietario V-CORE (l1)-Certified v6.0, que el autor presenta como formalmente verificado en Lean 4.

El interes de esta publicacion no reside en el modelo base, ampliamente conocido, sino en la metodologia de cuantizacion: el autor afirma haber aplicado medianas l1, compensacion de curvatura entre capas y codigos esfericos hiperbolicos E8 para reducir el peso de 15.316,5 MB a 4.943,9 MB, con una relacion de compresion declarada de 3,10x. La mayor parte de las capas se habrian convertido a INT4, con una capa en formato esferico E8 y ninguna en 1,58 bits pese a la etiqueta del repositorio.

La ficha debe leerse con cautela: el modelo tiene un volumen de descargas muy bajo (80), carece de licencia declarada, no expone pipeline ni resultados de benchmarks verificables en la informacion disponible, y depende de una libreria propia (`vcore-l1-certified`) ajena al ecosistema estandar de transformers. El numero real de parametros en safetensors es de 4.365.947.778, muy inferior a los aproximadamente 8.000 millones del modelo base, lo que sugiere una representacion empaquetada o parcial mas que una cuantizacion convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama, segun el modelo base DeepSeek-R1-Distill-Llama-8B) |
| Parametros totales | 4.365.947.778 (safetensors del repo); modelo base de aproximadamente 8.000 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (224 capas), esferico E8 (~1,0 bit/peso, 1 capa); etiqueta del repo indica 1,58-bit y 8-bit, sin correspondencia con el desglose declarado |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors; runtime propietario `vcore-l1-certified` (Python/PyTorch y C++17/AVX2 Q14) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del DeepSeek-R1-Distill-Llama-8B, un transformer decoder-only de tipo Llama afinado por destilacion a partir del R1 de DeepSeek. Sobre esa base, el autor aplica una cuantizacion post-entrenamiento con el motor V-CORE (l1)-Certified v6.0, que declara combinar medianas l1, compensacion de curvatura Cross-Layer y codigos esfericos hiperbolicos E8. No se ha realizado un nuevo entrenamiento ni un ajuste adicional segun la informacion disponible; la intervencion es exclusivamente de compresion de pesos.

El informe del autor incluye un certificado Lean 4 de 27 modulos sin `sorry`, una cota de deriva maxima por bloque de 0,0843, una comprobacion de matrices de Freivalds marcada como superada con un hash SHA-256 y una relacion de compresion de 3,10x. El desglose indica 0 capas en 1,58 bits, 224 capas en INT4, 1 capa en E8 esferico y 0 pares con compensacion Cross-Layer, lo que contradice parcialmente la etiqueta `1.58-bit` y la mencion a compensacion del propio README. No se especifican tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO, ya que no hay entrenamiento nuevo.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredados del destilado de DeepSeek-R1.
- Razonamiento matematico y resolucion de problemas tipo cadena de pensamiento, con etiquetas think en el modelo base.
- Generacion de codigo, segun las capacidades del modelo original.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no verificado en esta cuantizacion.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales: inferencia en modo entero puro (Q14) mediante runtime C++17/AVX2 propietario.

## Casos de uso

- Despliegue en entornos con memoria muy restringida: la compresion declarada de 15,3 GB a 4,9 GB permitiria ejecutar un modelo de razonamiento de la familia Llama 8B en GPUs de consumo con 8 GB de VRAM, siempre que se acepte el runtime propietario.
- Investigacion sobre cuantizacion formalmente verificada: util para reproducir o auditar el certificado Lean 4 y las cotas de deriva declaradas por el autor.
- Pruebas de inferencia entera en CPU: el binario `vcore-run` con AVX2 y modo `--integer-only` esta pensado para escenarios sin GPU, como estaciones de trabajo o dispositivos embebidos x86.
- Generacion de razonamiento en ingles para prototipos: tareas de resolucion de problemas matematicos o explicaciones paso a paso en fase de experimentacion, no en produccion.
- Evaluacion comparativa de motores de cuantizacion: sirve como referencia frente a GPTQ, AWQ o bitsandbytes en estudios academicos sobre degradacion de calidad.
- Docencia y demostraciones: ejemplo practico de codigos esfericos E8 y medianas l1 aplicados a un transformer, con material grafico y reporte incluidos en la model card.

## Benchmarks y rendimiento

El autor incluye dos imagenes de benchmark (`vcore_deepseek_r1_compression.png` y `vcore_deepseek_r1_bench.png`) y un reporte de compresion, pero no se han transcrito resultados numericos de MMLU, HumanEval, GSM8K ni similares en la informacion disponible. No se han publicado resultados de benchmarks verificables en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB en el formato empaquetado del repo (4,9 GB de pesos), mas overhead de cache KV y runtime.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100; el modelo deberia caber en GPUs de consumo de 8 GB o mas.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060, RTX 4060, RTX 4070 y superiores, condicionado a que el runtime `vcore-l1-certified` funcione correctamente.
- Opciones de despliegue: exclusivamente el paquete `vcore-l1-certified` (Python/PyTorch con `VCoreModelForCausalLM` y `VCoreDynamicCache`) o el binario C++17/AVX2 `vcore-run`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Llama-8B-V-CORE-L1 | 4.365.947.778 (empaquetado) | no disponible | INT4 + E8, runtime propio | no disponible | Hugging Face, 80 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Llama-8B | ~8.000 millones | 128K (modelo base) | BF16 original | Licencia Llama (modelo base) | Hugging Face, ampliamente adoptado |
| Meta-Llama-3.1-8B-Instruct | ~8.000 millones | 128K | BF16, GGUF, AWQ, GPTQ | Licencia comunitaria Llama 3.1 | Ecosistema estandar (vLLM, llama.cpp, Ollama) |
| DeepSeek-R1-Distill-Qwen-7B | ~7.600 millones | 128K | BF16, GGUF, AWQ | Licencia MIT (modelo base) | Hugging Face, ampliamente adoptado |

La comparativa es desfavorable en trazabilidad y soporte de ecosistema: las alternativas cuentan con licencia clara, soporte en multiples runtimes y comunidades activas, mientras que esta cuantizacion depende de una libreria propia sin adopcion verificable.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido, lo que desaconseja su adopcion en produccion.
- Trazabilidad limitada: autor con un unico modelo publicado, 0 likes y 80 descargas; no hay validacion independiente del certificado Lean 4 ni de las cotas de deriva.
- Inconsistencias internas: la etiqueta indica 1,58-bit y compensacion Cross-Layer, pero el desglose declara 0 capas en 1,58 bits y 0 pares compensados; ademas se etiqueta como 8-bit sin detallar donde.
- Dependencia de runtime propietario: requiere `vcore-l1-certified`, no integrado en transformers, vLLM, llama.cpp ni Ollama, lo que complica el despliegue y el mantenimiento.
- Riesgo de alucinacion: inherente a los modelos de razonamiento destilados, sin evaluacion publica de esta cuantizacion que lo cuantifique.
- Idioma: solo ingles declarado, sin soporte contrastado de castellano.
- Sesgos: no documentados por el autor; se heredan los del modelo base DeepSeek-R1-Distill-Llama-8B.
- Posible degradacion por cuantizacion agresiva a INT4 y E8 sin benchmarks publicados que la cuantifiquen.
- Fechas de creacion y actualizacion (diciembre de 2026) posteriores a la fecha habitual de publicacion de este tipo de derivados, lo que conviene verificar antes de confiar en los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/UniversalMetricMismatch/DeepSeek-R1-Distill-Llama-8B-V-CORE-L1
- Repositorio del motor: https://github.com/fomamarkov-creator/vcore-l1-certified
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
