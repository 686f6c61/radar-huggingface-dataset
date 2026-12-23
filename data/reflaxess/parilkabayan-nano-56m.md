# reflaxess/ParilkaBayan-Nano-56M

## Resumen

ParilkaBayan-Nano-56M es un detector multimodal de duplicados y reposts (el clasico "bayan", meme repetido en foros y chats) de solo 56 millones de parametros, desarrollado por el usuario reflaxess y publicado bajo licencia Apache 2.0. Combina dos codificadores congelados y destilados en un unico binario: un codificador de texto basado en deepvk/USER2-small (ModernBERT-small, 34,4M de parametros) y un codificador visual basado en facebook/dinov2-small (ViT-S/14 a 224x224, 21,6M de parametros), rematados por una cabeza de fusion propia de 136.261 parametros.

El modelo resuelve un problema muy concreto: decidir si un mensaje o imagen nueva es un duplicado de algo ya publicado en una ventana reciente (hasta 7 dias, con atencion sobre los top-5 candidatos), y graduar la gravedad en cuatro clases: normal, bayan, super bayan y giga bayan. Su interes radica en la eficiencia: sin LLM autorregresivo, con inferencia exclusiva en CPU mediante un runtime en C++20 con SIMD NEON (SDOT/asimddp) y cuantizacion Q8_0, consigue 5,30 ms para un texto de 64 tokens y 48,92 ms para una imagen en un Snapdragon 860.

El contexto de uso es la moderacion en dispositivos (bots de Telegram, foros, comunidades) en ruso e ingles, donde el coste de un modelo generativo seria desproporcionado. Los pesos se empaquetan en un formato binario propio `BYAN0001` alineado a 64 bytes y mapeable con `mmap`, con todas las graficas mas el tokenizador BPE incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal encoder fusion. Texto: ModernBERT-small (12 capas, d=384, 6 cabezas, GeGLU, RoPE). Vision: ViT-S/14 (12 capas, d=384, 6 cabezas, LayerScale). Cabeza de fusion: 136.261 parametros con atencion sobre top-5 candidatos de 7 dias |
| Parametros totales | 56M (34,4M texto + 21,6M vision + 136.261 cabeza de fusion) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No aplica en el sentido habitual (no es generativo). La codificacion de texto se evalua con L=64, 128 y 256 tokens; la ventana de comparacion del ring buffer es de 7 dias |
| Tipos de cuantizacion | Q8_0 (lineales) + FP16 (embeddings/patch) + FP32 (cabeza y normalizaciones); existe tambien version FP16 completa |
| Idiomas soportados | Ruso y ingles, con emparejamiento semantico y transfronterizo EN <-> RU |
| Licencia | Apache 2.0 (tanto el modelo como los encoders base USER2-small y dinov2-small) |
| Formato de pesos | Binario propio `BYAN0001` (q8_0: 76,87 MiB; fp16: 109,30 MiB), mas checkpoint PyTorch de la cabeza (`bayan_fusion_head.pt`, 539 KiB) y `config.json` |

## Arquitectura y entrenamiento

El modelo es un ensamblaje encoder-cabeza sin generacion autoregresiva. El codificador de texto proviene de deepvk/USER2-small (ModernBERT-small de 12 capas, dimension 384, 6 cabezas, activacion GeGLU de 576, RoPE con frecuencias de 160k y 10k), ajustado para tareas semanticas y de similitud cross-lingual ruso-ingles; produce embeddings de 384 dimensiones normalizados en L2. El codificador visual es facebook/dinov2-small (ViT-S/14 a 224x224, 12 capas, dimension 384, LayerScale), robusto frente a recortes, marcas de agua y recompresion JPEG. Ambos se exponen en el mismo espacio de 384 dimensiones.

La fusion se realiza en `BayanFusionHead`, que combina una atencion sobre los top-5 candidatos de un anillo temporal de 7 dias con estadisticas globales de reincidencia y emite una softmax de 4 clases (`0=` normal, `1=` bayan, `2=` super bayan, `3=` giga bayan). El calor de la softmax se calibra con `T=0.8853`, integrado en la capa de salida, y la configuracion expone un umbral por defecto `tau_bayan`. El entrenamiento de la cabeza se realizo en PyTorch con los encoders congelados; la model card no detalla el numero de tokens vistos, la composicion del dataset ni si hubo etapas de RLHF o DPO (no disponibles).

La innovacion tecnica principal es el empaquetado: todos los pesos, las normalizaciones y el tokenizador BPE viven en un unico archivo binario `BYAN0001` alineado a 64 bytes y mapeable en memoria, de modo que el runtime C++20 (repositorio billyhargroveofficial/bayan-checker) ejecuta la inferencia completa en CPU ARM64 sin dependencias de framework.

## Capacidades

- Deteccion de duplicados y reposts textuales, verificando similitud semantica entre mensajes.
- Deteccion de duplicados visuales a nivel de imagen, resistente a recortes, marcas de agua y recompresion JPEG.
- Emparejamiento cross-lingual ingles-ruso (detecta el mismo contenido expresado en ambos idiomas).
- Clasificacion graduada en cuatro niveles de reincidencia (normal, bayan, super bayan, giga bayan) con probabilidades calibradas.
- Busqueda sobre una ventana temporal de 7 dias mediante ring buffer (2.000 mensajes en 0,96 ms en movil).
- Inferencia en dispositivo (on-device) en CPU ARM64 con NEON, orientada a bots de Telegram.
- Tokenizacion BPE integrada y reproducible dentro del binario (paridad 500/500 con `AutoTokenizer` de Hugging Face).
- No es un modelo generativo: no produce texto libre ni mantiene conversacion multi-turno.

## Casos de uso

- Moderacion de bots de Telegram: cada mensaje nuevo se compara contra el ring buffer de 7 dias a un coste de 5 a 26 ms por texto; la cabeza devuelve si es duplicado y con que gravedad, permitiendo reaccion automatica o avisos.
- Deteccion de meme-bombing en comunidades de imagenes: la vision DINOv2 identifica reenvios del mismo meme aunque este recortado o recomprimido, conowserse 48,92 ms por imagen en un movil.
- Moderacion en foros bilingues ruso-ingles: el emparejamiento cross-lingual permite detectar que un usuario traduce y republica un contenido ya publicado, sin necesidad de reglas manuales.
- Analisis de reincidencia comunitaria: la graduacion en cuatro clases se puede usar para mantener un historial de comportamiento por usuario o canal (por ejemplo, escalar acciones cuando aparece un giga bayan).
- Filtrado previo (pre-moderation) antes de un LLM generativo: el modelo de 76,87 MiB descarta duplicados en milisegundos y solo los mensajes genuinos pasan a un pipeline mas caro.
- Despliegue en dispositivos sin GPU: la inferencia exclusivamente en CPU con NEON cabe en moviles, portatiles o Raspberry Pi, lo que permite moderar sin enviar el contenido a un servidor.
- Monitorizacion de bots en red (input autenticado en el pipeline de checks de `bayan-checker`): la paridad numerica con PyTorch (coseno minimo 0,999827 en el encoder de texto Q8_0) facilita validar las decisiones de produccion frente a la referencia.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Macro-F1 (holdout temporal) | 0,9802 | 1.486 ejemplos |
| Accuracy | 98,59% | 1.486 ejemplos |
| Tasa de falsos positivos en posts nuevos | 0,00% | 945/945 |
| Error de calibracion esperado (ECE) | 0,0114 | T=0,8853 baked-in |
| Paridad tokenizador C++20 vs HF | 500/500 (100%) | coincidencia exacta |
| Paridad enc. texto Q8_0 | min_cos = 0,999827 | FP16: 1,000000 |
| Paridad enc. vision Q8_0 | min_cos = 0,998845 | FP16: 0,999942 |
| Paridad FusionHead | max_prob_diff = 3e-7 | |

Latencia en dispositivo (`parilka_bayan_q8_0.byan`, 4 hilos, solo CPU):

| Operacion | Xiaomi Pad 5 (Snapdragon 860, 4xGold Kryo-485) | Apple M5 Pro |
|---|---:|---:|
| Texto USER2-small (L=64) | 5,30 ms | 1,15 ms |
| Texto USER2-small (L=128) | 10,59 ms | 2,63 ms |
| Texto USER2-small (L=256) | 26,12 ms | 6,30 ms |
| Vision DINOv2-small (224x224) | 48,92 ms | 11,48 ms |
| Escaneo de ring buffer (2.000 posts) | 0,96 ms | 0,07 ms |

No se han publicado resultados de benchmarks en comparativa con modelos de terceros (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; los pesos ocupados en RPMA son de 76,87 MiB (Q8_0) o 109,30 MiB (FP16), y la memoria adicional de activaciones y ring buffer es de unos cientos de MiB a 1 GiB ya que los activos de texto L<=256 son pequenos.
- GPU recomendadas: no aplica para el runtime oficial (C++20, CPU NEON). El modelo original puede ejecutarse con PyTorch y GPUs como A100, H100 o RTX 4090, pero esta variante no publica cifras en GPU; el mejor rendimiento AI publicado es en Apple M5 Pro.
- Gilt en GPU de consumo: tal como se distribuye (BYAN0001 + C++20 NEON) no esta pensado para GPU NVIDIA; su nicho es CPU ARM64. Con PyTorch si cabria en cualquier GPU aunque los encoders son congelados.
- Opciones de despliegue: runtime C++20 `bayan-checker` (repositorio billyhargroveofficial/bayan-checker, compilacion con CMake); en tarjeta de Hugging Face los pesos de PyTorch permiten cargar los encoders con `transformers`. vLLM, llama.cpp, Ollama o TGI no soportan el formato `BYAN0001` porque el modelo no es generativo.
- Latencia y throughput: 5,30 ms por texto de 64 tokens y 48,92 ms por imagen 224x224 en Snapdragon 860; 1,15 ms y 11,48 ms respectivamente en M5 Pro; escaneo de 2.000 posts en 0,96 ms.
- CPU ARM64 recomendada: los 4 nucleos Gold de Snapdragon 860 ya rinden con margen para un bot; se beneficia de SIMD NEON con `asimddp` (SDOT).

## Comparativa con modelos similares

| Modelo | Parametros | Modalidad | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| ParilkaBayan-Nano-56M | 56M | Texto + imagen | Deteccion de duplicados, 4 clases | Apache 2.0 | Binario BYAN0001 y PyTorch, autor reflaxess |
| deepvk/USER2-small | 34,4M (encoder de texto) | Texto | Embeddings semanticos ruso-ingles | Apache 2.0 | Hugging Face |
| facebook/dinov2-small | 21,6M (encoder visual) | Imagen | Embeddings visuales generales | Apache 2.0 | Hugging Face |
| Modelos de similitud CLIP (p. ej. CLIP ViT-B/32) | ~150M | Texto + imagen | Alineamiento imagen-texto | MIT (variantes) | Hugging Face |

Comparacion cualitativa: frente a un encoder generico como USER2-small o DINOv2-small, ParilkaBayan anade la cabeza de clasificacion entrenada especificamente para reincidencia y el empaquetado para CPU; frente a CLIP, es mucho mas pequeno (56M frente a ~150M) y esta especializado en duplicados intra-dominio en lugar de alineamiento imagen-texto. Los modelos comparables en la misma tarea especifica de deteccion de reposts en Telegram no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en la model card; el emparejamiento se limita a ruso e ingles y a modismos de comunidades de habla rusa, lo que puede reducir la precision en otros idiomas.
- Riesgo de alucinacion: no aplica en el sentido generativo (no produce texto), pero una probabilidad de duplicado alta no es prueba semantica de plagio, solo de similitud estadistica.
- Limitaciones de contexto: la ventana de comparacion es de 7 dias con atencion sobre top-5 candidatos; mensajes mas antiguos no se comparan. La cuantizacion Q8_0 reduce ligeramente el coseno (0,999827 en texto, 0,998845 en vision) frente a FP16.
- Restricciones de licencia: Apache 2.0 permitiu uso comercial, con la obligacion de mantener los avisos de licencia y atribucion a los modelos base (deepvk/USER2-small y facebook/dinov2-small, ambos Apache 2.0).
- Caveat para produccion: el runtime oficial es un binario C++20 propio en un repositorio externo de GitHub, no un ecosistema maduro; vLLM, Ollama y llama.cpp no lo soportan. El umbral por defecto `tau_bayan` debe reajustarse en cada comunidad porque el concept de "bayan" depende del contexto.
- El modelo se publico el 23 de diciembre de 2026 con 0 descargas y 0 likes; la madurez y el soporte comunitario estan por consolidarse.
- Las metricas de holdout (98,59% de accuracy, 0% de FP) provienen de una evaluacion del propio autor y no estan auditadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/reflaxess/ParilkaBayan-Nano-56M
- Repositorio de inferencia y bot (GitHub): https://github.com/billyhargroveofficial/bayan-checker
- Modelo base de texto: https://huggingface.co/deepvk/USER2-small
- Modelo base de vision: https://huggingface.co/facebook/dinov2-small
