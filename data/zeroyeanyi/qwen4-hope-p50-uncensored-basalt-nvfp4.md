# ZeroYeanyi/Qwen4-HOPE-P50-Uncensored-Basalt-NVFP4

## Resumen

Qwen4-HOPE-P50-Uncensored-Basalt-NVFP4 es un paquete de pesos cuantizados en NVFP4 del modelo Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token. El paquete lo publica el usuario ZeroYeanyi sobre el checkpoint intermedio `aadeshdev/Qwen4-35B-A3B-HOPE`, que aplica una poda del 50% de los expertos enrutados (de 256 a 128 por capa) sobre el modelo base de Qwen. Sobre esa version podada se ha fusionado un adaptador LoRA orientado a eliminar el comportamiento de rechazo ("uncensored"), y el resultado se ha convertido al formato de un solo archivo Basalt v0.7.1 en precision NVFP4.

El interes del artefacto es doble. Por un lado, demuestra una cadena de compresion agresiva (poda de expertos + cuantizacion de 4 bits) que reduce el modelo a un unico fichero de 33,78 GiB apto para servir con contexto largo (hasta 131.072 tokens segun el ejemplo de arranque) en hardware de consumo. Por otro, es un ejemplo de ingenieria reproducible: la model card documenta el proceso de fusion de forma verificable, con lista de los 100 tensores modificados, comprobaciones de rango previas a la escritura y hashes SHA-256.

No obstante, el autor declara explicitamente que no ha ejecutado benchmarks de capacidad ni de tendencia al rechazo, y que el perfil de decodificacion especulativa incluido es un seed uniforme sin calibrar. Cualquier evaluacion de calidad debe hacerse por cuenta del usuario antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp (Qwen4 MoE + QSA/GDN + PLE + Vision + MTP independiente) |
| Parametros totales | 35.000 millones (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3.000 millones (aproximado, segun denominacion A3B del base) |
| Longitud de contexto | hasta 131.072 tokens en el ejemplo de despliegue (`--max-context 131072`) |
| Tipos de cuantizacion | NVFP4 (4 bits, formato Basalt); el ejemplo de arranque usa KV cache int8 |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache-2.0 (base y checkpoints upstream); el LoRA se rige por su propio repositorio |
| Formato de pesos | Basalt single-file (136 fragmentos de 256 MiB, concatenables) |
| Capas | 40 |
| Expertos enrutados por capa | 128 (MTP mantiene 256 independientes) |
| Tamano del paquete | 33,781 GiB (36.271.747.185 bytes) |
| SHA-256 | `55fa6a2eb6de201b6697d3b721ef5175a2672dc2e9f07d5e3bd60672a557d992` |
| Libreria | basalt v0.7.1 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura qwen4exp del Qwen4-35B-A3B: un transformer MoE de 40 capas con 128 expertos enrutados por capa tras la poda (originalmente 256), atencion hibrida que combina QSA (Qwen Sparse Attention) con GDN, embeddings posicionales de tipo PLE, una torre de vision y una cabeza MTP (Multi-Token Prediction) independiente que conserva sus 256 expertos. La poda HOPE reduce a la mitad el numero de expertos enrutados sin tocar las capas de atencion, lo que permite reutilizar adaptadores LoRA entrenados sobre el modelo original.

El entrenamiento original del base corresponde a Qwen y no se detalla en la informacion disponible (numero de tokens, composicion del dataset, fases de RLHF/DPO). Lo que si esta documentado es el post-procesado: la fusion del LoRA `benthecarman/Qwen4-35B-A3B-uncensored` (r=32, alpha=32, solo atencion) se realiza en streaming, abriendo un fragmento a la vez con mmap, verificando previamente que los 100 modulos del adaptador (proyecciones `qkv`, `o` e `in_proj_qkv`/`out_proj` de GDN en las 40 capas) coinciden en forma y rango, y calculando `W + scaling × (B @ A)` en float64 con una unica ronda de redondeo BF16 RNE. Los tensores no afectados se copian byte a byte. La cuantizacion posterior a NVFP4 la realiza Basalt v0.7.1.

## Capacidades

- Generacion de texto conversacional en chino e ingles; el autor confirma dialogos en chino sin NaN/Inf.
- Razonamiento y generacion de codigo heredados del base Qwen4-35B-A3B (no verificados con benchmarks en este paquete).
- Capacidades multimodales latentes por la torre de vision del base, aunque el ejemplo de despliegue las desactiva (`--vision off`).
- Decodificacion especulativa con `--spec 8` y perfil `qwen4exp-40x128.prof` (el incluido es un seed uniforme sin calibrar).
- Soporte de KV cache en int8 y cache de expertos configurable (`--expert-cache auto`).
- Comportamiento "uncensored" por el LoRA fusionado, orientado a reducir rechazos; el efecto no esta cuantificado.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Despliegue local de un MoE de 35B en GPU de consumo: con 12 GiB de VRAM (RTX 5070 Ti Laptop) el autor reporta carga en 5,9 s y 124,6 tok/s de decode a contexto 32.768, lo que permite servir un modelo grande en un portatil.
- Prototipado de asistentes conversacionales en chino e ingles: el modelo mantiene dialogos multi-turno con contexto de hasta 131.072 tokens, adecuado para sesiones largas o documentos extensos.
- Investigacion sobre poda de expertos: el paquete sirve como referencia reproducible para estudiar el impacto de reducir de 256 a 128 expertos por capa manteniendo la atencion intacta.
- Experimentacion con cuantizacion NVFP4: util para medir degradacion de calidad frente al BF16 upstream en tareas de generacion libre.
- Generacion de codigo en local para entornos con requisitos de privacidad, siempre que se valide la calidad con evaluaciones propias (HumanEval, etc.) antes de usarlo en produccion.
- Estudio de alineacion y rechazo: el LoRA "uncensored" permite comparar tasas de rechazo frente al modelo base, aunque el autor no aporta metricas tipo XSTest.
- Servicio de inferencia con decodificacion especulativa: el soporte de `--spec 8` y perfiles permite experimentar con aceleracion por speculative decoding en el runtime Basalt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, C-Eval, IFEval) ni de rechazo (XSTest) en la informacion disponible. El autor lo declara explicitamente.

Unica medicion aportada, de caracter local y no representativa:

| Metrica | Valor (RTX 5070 Ti Laptop, 12 GiB, KV int8, `--spec 8`) |
|---|---|
| Contexto | 32.768 tokens |
| Carga | 11,2 GiB / 5,9 s |
| Decode | 124,6 tok/s |
| Tasa de aceptacion especulativa | 69% |

## Requisitos de hardware

- VRAM estimada: el paquete pesa 33,78 GiB; el autor lo ejecuta en una GPU de 12 GiB gracias a la cache de expertos y al streaming de pesos de Basalt, con 11,2 GiB ocupados a contexto 32.768 y KV int8.
- GPU recomendadas: el autor solo valida RTX 5070 Ti Laptop (12 GiB). No hay datos para A100, H100 ni RTX 4090 en la informacion disponible.
- Configuracion de 8 GiB de VRAM y 16 GiB de RAM: no verificada para P50 (si existe para la variante P37.5).
- Despliegue: exclusivamente mediante el runtime Basalt v0.7.1 (`basalt serve`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Parametros de servicio relevantes: `--max-context 131072`, `--kv int8`, `--max-running 1`, `--vision off`, `--fit-max-tokens`, `--ple-io direct`, `--expert-cache auto`, `--spec 8`.
- Throughput observado: 124,6 tok/s de decode con aceptacion especulativa del 69% en la configuracion citada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-HOPE-P50-Uncensored-Basalt-NVFP4 | 35B totales / ~3B activos, 128 expertos | hasta 131.072 | NVFP4 | Apache-2.0 | Este paquete; sin benchmarks publicados |
| Qwen4-HOPE-P50-Basalt-NVFP4 | 35B / ~3B, 128 expertos | hasta 131.072 | NVFP4 | Apache-2.0 | Version estandar sin LoRA uncensored |
| Qwen4-HOPE-P37.5-Basalt-NVFP4 | 35B / ~3B, 160 expertos | hasta 131.072 | NVFP4 | Apache-2.0 | Poda del 37,5%; mas expertos, mayor coste |
| aadeshdev/Qwen4-35B-A3B-HOPE (BF16/P50) | 35B / ~3B, 128 expertos | no disponible | BF16 | Apache-2.0 | Checkpoint upstream sin cuantizar |
| Qwen/Qwen4-35B-A3B | 35B / ~3B, 256 expertos | no disponible | BF16 | Apache-2.0 | Modelo base original sin poda |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay datos de GSM8K, IFEval, C-Eval ni XSTest, por lo que no puede afirmarse que la poda o la fusion del LoRA preserven la calidad del base.
- El efecto "uncensored" no esta cuantificado: no se ha medido la tasa de rechazo con XSTest ni con otras pruebas de seguridad.
- El perfil de decodificacion especulativa incluido (`qwen4exp-40x128.prof`) es un seed uniforme sin calibrar; solo garantiza el arranque, no el rendimiento optimo.
- El modelo solo declara soporte de chino e ingles; el rendimiento en castellano no esta verificado.
- El router de 128 expertos usa la ruta generica sin optimizacion fused, lo que puede penalizar el throughput.
- Los perfiles de MTP (256 expertos) y del modelo principal (128 expertos) son independientes e incompatibles entre si.
- La configuracion de 8 GiB de VRAM / 16 GiB de RAM no esta validada para esta variante P50.
- Licencia Apache-2.0 para base y upstream, pero el LoRA `benthecarman/Qwen4-35B-A3B-uncensored` tiene sus propios terminos que deben respetarse; el paquete no implica endoso de los autores originales.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; deben asumirse los del modelo base Qwen4-35B-A3B.
- El repositorio no incluye los manifiestos de fusion (`merge-manifest.json`, `modified-tensors.json`, `sha256-manifest.json`), solo el hash global del paquete.
- Requiere el runtime Basalt; no es portable a otros motores de inferencia sin conversion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZeroYeanyi/Qwen4-HOPE-P50-Uncensored-Basalt-NVFP4
- Checkpoint upstream BF16/P50: https://huggingface.co/aadeshdev/Qwen4-35B-A3B-HOPE
- LoRA uncensored: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante estandar P50: https://huggingface.co/ZeroYeanyi/Qwen4-HOPE-P50-Basalt-NVFP4
- Variante estandar P37.5: https://huggingface.co/ZeroYeanyi/Qwen4-HOPE-P37.5-Basalt-NVFP4
- Variante uncensored P37.5: https://huggingface.co/ZeroYeanyi/Qwen4-HOPE-P37.5-Uncensored-Basalt-NVFP4
- Runtime Basalt: https://github.com/basalt-ai
