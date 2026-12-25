# yousa0624/qingka-food-qwen35-2b-litertlm

## Resumen

QingKa-Food-Qwen3.5-2B LiteRT-LM es un paquete de inferencia en disco (`.litertlm`) derivado del modelo base `unsloth/Qwen3.5-2B`, ajustado mediante LoRA para estimar informacion nutricional de comida china a partir de texto y exportado al formato LiteRT-LM GPU composite del proyecto `john-rocky/hf-to-litertlm`. Lo publica el usuario `yousa0624` y esta pensado para ejecutarse integramente en el dispositivo (Android arm64, iOS, macOS, Windows y Linux) como motor de registro dietetico conversacional dentro de la aplicacion QingKa ("轻卡").

El modelo resuelve un problema acotado: convertir frases cortas en chino sobre comidas (registro de una frase, modificaciones y borrados en varios turnos, estimacion de nutrientes por nombre de plato) en estructuras JSON con gramos, calorias, proteinas, grasas, carbohidratos y sodio. No incorpora proyector visual, por lo que trabaja solo con texto: no hace reconocimiento de imagenes ni OCR de etiquetas nutricionales.

Su relevancia es practica: demuestra un flujo reproducible de LoRA sobre un modelo de 2B, fusionado en los pesos, cuantizado a int8 por canales y empaquetado en un unico archivo `.litertlm` de 2,05 GB con pesos externalizados y cache de 4096 tokens, compatible con el runtime nativo LiteRT-LM 0.21.x y con `llamadart` 0.37. El repo tiene 0 descargas y 0 likes, y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 con proyecciones GatedDeltaNet (según metadatos del ajuste LoRA); paquete LiteRT-LM GPU composite |
| Parametros totales | 2B (según el nombre y el modelo base `unsloth/Qwen3.5-2B`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (`--cache_length=4096`) |
| Tipos de cuantizacion | pesos int8 simetricos por canal, con `in_proj_a` e `in_proj_b` en punto flotante; activaciones fp32 |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM GPU composite); existe variante GGUF en otro repo |
| Tamano del archivo | 2.045.526.016 bytes (aprox. 2,05 GB) |
| Modelo base | `unsloth/Qwen3.5-2B` en el commit `fffbc0d8711cf87df6d1f97938c5e50ef94aadc7` |
| Runtime recomendado | LiteRT-LM 0.20.1+ (recomendado 0.21.x, alineado con `llamadart` 0.37.0 `v0.21.0-3`) |
| SHA-256 | `ad81cbd01cf3912604d17dd6b5aca2a363e8a6304804c9e08eb6f0dfe58c20be` |

## Arquitectura y entrenamiento

El modelo es un Qwen3.5 de 2B adaptado con un LoRA de rango 16 y alpha 16 aplicado sobre las proyecciones de atencion, MLP y GatedDeltaNet del modelo base. El adaptador se fusiono de forma incremental (streaming) en los pesos del modelo base antes de la conversion, por lo que el artefacto final no necesita cargar pesos de adaptador por separado.

La conversion se hizo con la receta para Qwen3.5-2B GPU composite v0200 de `john-rocky/hf-to-litertlm`, usando `litert-torch` (commits `65aafa499fb696587c7e9abfc9ee15c5a87eda84` y `fe5c2bd87e53b0c99b1dfef9a55ca68b7022a096`), con `--apply_gpu_composites=True`, `--externalize_weights=False`, `--cache_length=4096` y longitudes de prefill `[1024,512,256,128,64,32,16,8,4,2,1]`. La cuantizacion es int8 simetrica por canal (dejando `in_proj_a` e `in_proj_b` en punto flotante) con activaciones fp32. El empaquetado final externaliza 1380 pesos int8 y mantiene inline 432 pesos de punto flotante con 32768 elementos o menos; el `conv_state` se convierte a channels-last y se reempaqueta, requisito de LiteRT-LM 0.20+ para GPU. Los metadatos (`qwen35_2b_gpu_composite.pbtext`) usan la plantilla de Qwen3 con stop tokens 248044 y 248046, y el tokenizer de Hugging Face se incrusta en un segmento zlib.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del corpus dietetico de QingKa, ni sobre fases de RLHF o DPO. Todos los datos de entrenamiento provistos se limitan a la configuracion del LoRA.

## Capacidades

- Generacion de texto en chino e ingles con el modelo base Qwen3.5-2B.
- Estimacion nutricional por nombre de plato chino: devuelve JSON con `name`, `grams`, `calories`, `protein`, `fat`, `carbs` y `sodium`.
- Registro dietetico de una frase y edicion conversacional de varios turnos (anadir, modificar, eliminar entradas).
- Resolucion de preguntas breves de nutricion sobre alimentos, como el ejemplo verificado "一碗米饭多少热量？".
- Aritmetica basica (la prueba de humo confirma `17 * 23` -> `391`).
- Operacion en modo no-pensante forzado: el autor indica que todas las peticiones deben ir con etiquetas think desactivadas (`enable_thinking=false`).
- Ejecucion on-device con delegacion GPU y retroceso automatico a CPU.
- Enrutamiento por plantilla Qwen3 con stop tokens especificos (248044, 248046) y cache de 4096 tokens.
- No soporta vision ni OCR de etiquetas nutricionales: no hay proyector visual.
- Soporte de tool calling o function calling: no disponible (no documentado).

## Casos de uso

- Registro dietetico conversacional en aplicacion movil: el usuario escribe "comi dos huevos y una manzana" y el modelo devuelve entradas JSON por alimento, editables en los turnos siguientes; el contexto de 4096 tokens permite mantener varias comidas en la misma sesion.
- Composicion de comidas por nombre de plato: a partir de "番茄炒蛋" se obtiene `{"name":"番茄炒蛋","grams":200,"calories":280,"protein":18,"fat":18,"carbs":14,"sodium":800}`, util para estimar macronutrientes sin base de datos externa.
- Asistente sin conexion en Android o iOS: al distribuirse como archivo `.litertlm` unico de 2,05 GB con delegacion GPU, funciona en el dispositivo sin subir datos de salud a servidores, lo que simplifica el cumplimiento de privacidad.
- Correccion y borrado en conversaciones y borrado de multi-turno: el modelo soporta ediciones y borrado por nombre o descripcion (por ejemplo, eliminar la entrada "一碗米饭" del diario), lo que evita reconstruir el diario manualmente.
- Resolucion de dudas nutricionales rapidas dentro de la app: preguntas cortas del tipo "一碗米饭多少热量？" se responden con JSON de valores estimados (`grams` 200, `calories` 248), apto para un widget de consulta.
- Autenticacion de despliegue mediante huella: el autor indica que la aplicacion verifica el archivo con SHA-256 (`ad81cbd0...`), lo que permite fijar la version del modelo en un catalogo local (`LocalModelCatalog.custom`) y asegurar que no se ejecuta un artefacto modificado.
- Despliegue en escritorio Windows y Linux: al ejecutarse LiteRT-LM sobre CPU, puede integrarse en aplicaciones de escritorio de seguimiento dietetico que no tengan GPU compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos resultados verificados por el autor son pruebas de humo en el motor `litert-lm` 0.21.0 con backend CPU, `max_num_tokens=4096`, `top_k=1` y modo no-pensante (sin gramatica JSON):

| Prueba | Salida |
|---|---|
| "番茄炒蛋" | `{"name":"番茄炒蛋","grams":200,"calories":280,"protein":18,"fat":18,"carbs":14,"sodium":800}` |
| "一碗米饭多少热量？" | `{"name":"一碗米饭","grams":200,"calories":248}` |
| `17 * 23` | `391` |

## Requisitos de hardware

- Huella del artefacto: 2,05 GB en disco (2.045.526.016 bytes); la RAM en ejecucion debe acomodar el paquete cargado, aunque los pesos int8 se externalizan para reducir el pico.
- El autor valido la conversion en Google Colab con 12,7 GB de RAM y sin GPU, pero el cliente `litert-lm` 0.19.1 se queda sin memoria (rc=-9) al compilar y cargar el paquete v0200 en ese entorno.
- Runtime: LiteRT-LM 0.21.x (minimo 0.20.1+); `llamadart` 0.37.0 incorpora el runtime nativo `v0.21.0-3`.
- Plataformas con GPU: Android arm64, iOS y macOS mediante delegacion GPU, con retroceso automatico a CPU si falla.
- Plataformas solo CPU: Windows y Linux.
- GPU recomendadas (A100, H100, RTX 4090): no disponible; el objetivo es movil y portatil, no servidor.
- En cualquier caso, no se indica VRAM minima; no disponible.
- Opciones de despliegue: LiteRT-LM Python Engine (backend CPU documentado) y `llamadart` 0.37+; vLLM, llama.cpp, Ollama y TGI no estan soportados para esta variante LiteRT-LM (existe otra variante GGUF para llama.cpp con aceleracion Vulkan GPU).
- Latencia y throughput: no disponible; solo se documenta que la inferencia de humo en CPU funciona.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| yousa0624/qingka-food-qwen35-2b-litertlm | 2B (Qwen3.5, LoRA dieta china) | 4096 | `.litertlm` GPU composite, int8 | Apache 2.0 | Foco en nutricion de comida china, 0 descargas, runtime LiteRT-LM |
| unsloth/Qwen3.5-2B (base) | 2B | no disponible | safetensors | no disponible en la ficha | Generico, sin ajuste nutricional; YAML de apache-2.0 heredado |
| yousa0624/qingka-food-qwen35-2b-gguf | 2B (mismo ajuste) | no disponible | GGUF | no disponible en la ficha | Variante para llama.cpp con Vulkan GPU |

No hay datos de benchmarks que permitan comparar rendimiento numerico entre estas alternativas en la informacion disponible.

## Limitaciones y advertencias

- Solo texto: no hay proyector visual ni OCR, por lo que no puede procesar fotos de platos ni etiquetas de envases.
- Idiomas limitados a chino e ingles; el ajuste nutricional es especifico de comida china, y no hay evidencia de transferencia a cocina occidental.
- El modo pensante debe mantenerse desactivado (`enable_thinking=false`): el artefacto no esta configurado para emitir ni manejar razonamiento extendido.
- Riesgo de alucinacion y sobreprecision: los valores nutricionales son estimaciones generadas sin acceso a una base de datos de composicion de alimentos; los ejemplos (`sodium` 800, `grams` 200) muestran cifras redondas que no deben tratarse como datos de referencia.
- No usar como consejo medico o dietetico profesional; las estimaciones pueden no ser fiables para gestiones clinicas.
- Repositorio muy reciente (creado y actualizado el 25 de diciembre de 2026) con 0 descargas y 0 likes: no hay evidencia de uso en produccion por terceros.
- Requiere LiteRT-LM 0.20.1+ (recomendado 0.21.x); versiones anteriores provocan OOM al compilar el paquete v0200.
- Los datos de entrenamiento (tokens, dataset, RLHF/DPO) no estan documentados, lo que dificulta evaluar sesgos y cobertura.
- La licencia Apache 2.0 permite uso comercial, pero hereda las obligaciones de atribucion y las advertencias del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/yousa0624/qingka-food-qwen35-2b-litertlm
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Variante GGUF: https://huggingface.co/yousa0624/qingka-food-qwen35-2b-gguf
- Receta de conversion: https://github.com/john-rocky/hf-to-litertlm
- Commit de LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM/commit/65aafa499fb696587c7e9abfc9ee15c5a87eda84 (referencia de `litert-torch`)
- Commit de `litert_lm_builder.py`: https://github.com/google-ai-edge/LiteRT-LM/commit/fe5c2bd87e53b0c99b1dfef9a55ca68b7022a096
- Runtime `llamadart`: no disponible (no se proporciona URL en la informacion)
- App QingKa / `LocalModelCatalog.custom`: no disponible (no se proporciona URL en la informacion)
- Demo o demo online: no disponible
