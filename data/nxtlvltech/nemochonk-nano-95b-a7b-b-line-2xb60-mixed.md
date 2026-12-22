# nxtlvltech/NemoChonk-Nano-95B-A7B-B-Line-2xB60-Mixed

## Resumen

NemoChonk-Nano-95B-A7B-B-Line-2xB60-Mixed es un empaquetado de pesos cuantizados de forma heterogenea y selectiva por capas del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un transformer de tipo Mixture-of-Experts (MoE) de 95.000 millones de parametros totales con 7.000 millones activos por token. Lo publica el usuario `nxtlvltech` y esta disenado especificamente para ejecutarse en 2x Intel Arc Pro B60 (48 GiB de VRAM en total), siendo tambien compatible con configuraciones de 2x o 4x Intel Arc Pro B70.

El pack ocupa 41,384 GiB y combina precisiones nativas OCP MXFP4, IQ3_S e IQ2_S con dithering de signo cero sobre las proyecciones MoE, manteniendo el tronco denso en Q6_K, Q8_0 y BF16 para los routers. Su relevancia radica en que permite servir un modelo MoE de 95B en hardware consumer de gama profesional con VRAM limitada, dejando unos 6,6 GiB libres para cache KV y espacio de trabajo, y superando en metricas de fidelidad (KL y paridad greedy) a cuantizaciones GGUF comunitarias como `UD-IQ3_XXS`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion dispersa DSA y activacion `clamped_relu2` |
| Parametros totales | 95B (segun denominacion del modelo base) |
| Parametros activos | 7B (segun denominacion A7B) |
| Longitud de contexto | 262.144 tokens (segun el benchmark `kl2k-full` de 262.144 posiciones) |
| Tipos de cuantizacion | MXFP4 nativo (24 capas MoE `up`), IQ3_S + dithering (4 capas `up` y 12 `down`), IQ2_S + dithering (16 `down`), Q6_K (376 matrices densas), Q8_0 (`token_embd` y `output`), BF16 (52 routers y proyecciones DSA), F32 (490 normas/sesgos), F16 (72 tensores) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (categoria "other") |
| Formato de pesos | safetensors (28 ficheros MoE + tronco denso) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 95B parametros totales y 7B activos, con 28 capas MoE identificadas en el empaquetado (`blk.03` a `blk.37`), routers por capa y proyecciones de atencion dispersa DSA (`indexer.*`). La activacion de las proyecciones MoE emplea `clamped_relu2` (ReLU al cuadrado con recorte), una no linealidad que amplifica la sensibilidad a sesgos de cuantizacion en las proyecciones `down`.

El pack aplica una estrategia de cuantizacion selectiva por capas: conserva 24 de las 28 proyecciones MoE `up` en MXFP4 nativo bit-exacto (12.288 expertos), cuantiza las 4 proyecciones `up` tempranas y 12 proyecciones `down` sensibles a IQ3_S, y las 16 proyecciones `down` restantes a IQ2_S. Ademas aplica un dithering alternante de signo cero de +-1e-7 sobre los pesos MXFP4 exactamente nulos antes de la codificacion IQ en rejilla impar, para eliminar el sesgo DC positivo que degradaria las proyecciones `down` con ReLU al cuadrado. El tronco denso se mantiene en Q6_K (376 matrices), Q8_0 (embedding y cabeza de salida), BF16 (52 routers y proyecciones DSA) y F32 (490 normas). No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens ni procesos de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto autoregresiva con ventana de contexto de hasta 262.144 tokens.
- Razonamiento y codigo: el benchmark de evaluacion incluye ventanas de codigo y prosa, con KL especifico por dominio.
- Capacidades multilingues en 10 idiomas: ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso y chino.
- Soporte de arquitectura MoE con enrutamiento disperso (7B parametros activos por token).
- Atencion dispersa DSA (`indexer.*`) para eficiencia en contextos largos.
- No se documenta en la informacion disponible si el modelo soporta tool calling, function calling, modo thinking, vision o audio.

## Casos de uso

- Despliegue en estaciones de trabajo con 2x Intel Arc Pro B60: el pack cabe en 48 GiB de VRAM con 6,6 GiB de margen para cache KV, lo que permite servir el modelo en local sin GPU de datacenter.
- Generacion de codigo asistida en IDE: el modelo mantiene un KL de 0,095 en codigo y un 95,31% de acuerdo Top-1 con la referencia BF16, adecuado para autocompletado y generacion de funciones en entornos de desarrollo con contexto largo.
- Analisis de documentos extensos: con 262.144 tokens de contexto, puede procesar repositorios completos, libros tecnicos o expedientes largos en una sola pasada.
- Atencion al cliente multilingue: cubre 10 idiomas y permite conversaciones multi-turno con contexto extenso en una unica instancia.
- Investigacion y evaluacion de cuantizaciones: el pack incluye `manifest.json`, `tier_map.json` y `SHA256SUMS` (34/34 ficheros verificados), lo que facilita reproducir experimentos de cuantizacion selectiva por capas.
- Servicio de inferencia en entornos con restricciones de VRAM: al ocupar 41,384 GiB frente a los ~180 GiB del BF16, permite ejecutar el modelo en hardware de gama profesional Intel Arc con SYCL.
- Traduccion y generacion multilingue en produccion: el soporte de 10 idiomas y la fidelidad medida en prosa (KL 0,01846) lo hacen apto para tareas de redaccion y traduccion.

## Benchmarks y rendimiento

Evaluacion sobre benchmark `kl2k-full` de 192 posiciones (24 ventanas x 8 posiciones, 96 de codigo y 96 de prosa) y rubrica greedy de 8 prompts contra referencia BF16 (`ref_ppl = 4,5624`, `code_ppl = 2,3562`, `prose_ppl = 8,8342`):

| Variante | Tamano (GiB) | KL_all medio | KL_all mediana | KL_code | KL_prose | Top-1 | PPL | Rubrica greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 referencia | ~180 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 100,00% | 4,5624 | 7/8 |
| B-Line 2xB60 Mixed (este pack) | 41,384 | 0,05681 | 0,00951 | 0,09516 | 0,01846 | 95,31% | 5,1027 | 7/8 |
| B-Line Uniform IQ3_S + Dither | 40,352 | 0,08099 | 0,01743 | 0,13095 | 0,03103 | 89,58% | 5,0832 | 6/8 |
| Unsloth UD-IQ3_XXS (GGUF) | 38,557 | 0,07035 | 0,02030 | 0,10404 | 0,03667 | 93,75% | 4,9323 | 6/8 |
| B-Line MXFP4+Q8 (2x/4x B70) | 49,636 | 0,00467 | 0,00089 | 0,00753 | 0,00181 | 97,40% | 4,6741 | 7/8 |

El pack supera a `Unsloth UD-IQ3_XXS` con un 19,2% menos de KL medio, 2,13x menos KL mediana, +1,56 puntos porcentuales de Top-1 y aproximadamente 2,0x menos KL en prosa. La coincidencia exacta 48/48 es de 1/8 frente a 0/8 de las alternativas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 41,384 GiB de pesos, mas unos 6,6 GiB de margen para cache KV y espacio de trabajo en 48 GiB totales.
- GPU recomendadas: 2x Intel Arc Pro B60 (48 GiB totales) como objetivo principal; 2x o 4x Intel Arc Pro B70 como configuracion alternativa compatible.
- No cabe en GPU consumer de gama media (RTX 4090 de 24 GiB, RTX 5090 de 32 GiB) sin descarga parcial a RAM o cuantizacion adicional.
- Opciones de despliegue: el pack usa formato safetensors y stack SYCL para Intel Arc; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Fidelidad (KL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-B-Line-2xB60-Mixed | 95B totales / 7B activos | 262.144 | 41,384 GiB | 0,05681 | mistral-5-ecosystem-open-weight-license | Hugging Face, 16 descargas |
| B-Line Uniform IQ3_S + Dither | 95B / 7B | 262.144 | 40,352 GiB | 0,08099 | misma base | Hugging Face |
| Unsloth UD-IQ3_XXS (GGUF) | 95B / 7B | 262.144 | 38,557 GiB | 0,07035 | misma base | Hugging Face |
| B-Line MXFP4+Q8 (2x/4x B70) | 95B / 7B | 262.144 | 49,636 GiB | 0,00467 | misma base | Hugging Face |
| BF16 referencia | 95B / 7B | 262.144 | ~180 GiB | 0,00000 | misma base | Hugging Face |

## Limitaciones y advertencias

- La licencia `mistral-5-ecosystem-open-weight-license` es de categoria "other" y no es una licencia permisiva estandar; es necesario revisar `LICENSE.md` antes de cualquier uso comercial.
- El pack esta optimizado para hardware Intel Arc (SYCL); su rendimiento en GPU NVIDIA o AMD no esta documentado.
- El modelo puede alucinar contenido, especialmente en tareas factuales, al igual que el modelo base del que deriva.
- La cuantizacion IQ2_S aplicada a 16 proyecciones `down` introduce perdida de precision en esas capas, aunque el dithering de signo cero mitiga el sesgo DC.
- La coincidencia exacta 48/48 con la referencia BF16 es de solo 1/8 en la rubrica greedy, lo que indica divergencias en generaciones largas.
- No se documenta soporte de tool calling, function calling ni modo thinking, por lo que no se debe asumir su disponibilidad en produccion.
- Los sesgos conocidos del modelo base no se detallan en la informacion proporcionada.
- El numero de descargas (16) y likes (0) es bajo, por lo que el modelo tiene poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/nxtlvltech/NemoChonk-Nano-95B-A7B-B-Line-2xB60-Mixed
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio B-Line: https://github.com/nxtlvlyt/b-line
- Release B-Line v1.4.4: https://github.com/nxtlvlyt/b-line/releases/tag/v1.4.4
- Imagen de portada: https://raw.githubusercontent.com/nxtlvlyt/b-line/main/docs/images/nemo-b70-hero.png
