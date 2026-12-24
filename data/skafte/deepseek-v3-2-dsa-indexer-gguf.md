# skafte/DeepSeek-V3.2-DSA-Indexer-GGUF

## Resumen

DeepSeek-V3.2-DSA-Indexer-GGUF es un sidecar GGUF que contiene exclusivamente los pesos del Lightning Indexer de DeepSeek Sparse Attention (DSA), extraidos del modelo `deepseek-ai/DeepSeek-V3.2` de DeepSeek. No es un modelo generativo completo, sino un fichero auxiliar de 904.810.816 bytes (0,84 GiB) con 851.524.864 parametros en pesos, pensado para usarse junto a los GGUF completos de DeepSeek-V3.2 que omiten los tensores del indexer.

Su funcion es habilitar la atencion dispersa en el motor de inferencia mako: sin este fichero, mako cae a atencion MLA densa O(N^2); con el, los contextos por encima de 2048 tokens atienden solo a las 2048 claves seleccionadas por token, manteniendo rapidos el prefill y el decode en contextos largos.

Es relevante porque permite recuperar el comportamiento de atencion dispersa original de DeepSeek-V3.2 en despliegues cuantizados de gran contexto (hasta 131072 tokens en los ejemplos de uso), sin necesidad de recomprimir el modelo completo ni de mantener los tensores del indexer en el GGUF principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sidecar de pesos del Lightning Indexer de DeepSeek Sparse Attention (DSA) para DeepSeek-V3.2 |
| Parametros totales | 851.524.864 (pesos del indexer, segun metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE por si mismo; hereda la arquitectura del modelo base DeepSeek-V3.2) |
| Longitud de contexto | Hasta 131072 tokens en los ejemplos de uso con mako; el indexer selecciona top_k = 2048 claves por token |
| Tipos de cuantizacion | Q8_0 para los tensores del indexer; F32 para las normas k_norm |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (un unico fichero `DeepSeek-V3.2-DSA-Indexer-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El fichero contiene 305 tensores distribuidos en las 61 capas del modelo base (`blk.{0..60}`): `indexer.attn_q_b.weight`, `indexer.attn_k.weight` y `indexer.proj.weight` en Q8_0, junto con `indexer.k_norm.weight` e `indexer.k_norm.bias` en F32. Los metadatos declaran `deepseek2.attention.indexer.head_count = 64`, `key_length = 128` y `top_k = 2048`.

La extraccion se realizo desde `deepseek-ai/DeepSeek-V3.2` (tensores FP8 E4M3 por bloques desquantizados y `weights_proj` en BF16, empaquetados posteriormente a Q8_0) mediante el script `tools/ds32_extract_indexer.py` del repositorio mako. No se trata de un modelo entrenado de forma independiente: no hay informacion sobre datos de entrenamiento, RLHF o DPO propios, ya que los pesos provienen integramente del modelo base.

## Capacidades

- Indexacion dispersa de claves para atencion DSA: selecciona las top 2048 claves por token cuando el contexto supera 2048 tokens.
- Habilitacion de atencion dispersa en mako para GGUF de DeepSeek-V3.2 que no incluyen los tensores del indexer (por ejemplo, `unsloth/DeepSeek-V3.2-GGUF`).
- Compatibilidad con calibracion de perfil de enrutamiento de expertos mediante `mako_calibrate`.
- Compatibilidad con `mako_serve` para servir el modelo base con parametros como `--miss-penalty`, `--ctx`, `--decensor`, `--ablate-mode project-pos` y `--learn`.
- No genera texto por si mismo: todas las capacidades generativas (texto, razonamiento, codigo, tool calling, agentes, multilingue) dependen del modelo base DeepSeek-V3.2 con el que se empareja, y no estan documentadas en esta ficha.

## Casos de uso

- Inferencia de largo contexto con DeepSeek-V3.2 en mako: cargar el sidecar junto al GGUF principal con `--indexer` para que los contextos superiores a 2048 tokens usen atencion dispersa en lugar de MLA densa O(N^2), reduciendo coste de prefill y decode.
- Servicio de chat con ventanas de 131072 tokens: usar `mako_serve --ctx 131072` para mantener conversaciones o documentos largos sin degradar el rendimiento por atencion cuadratica.
- Recuperacion de calidad de atencion del modelo original: los GGUF de terceros que omiten los tensores del indexer pierden la seleccion top-k; este sidecar restituye el comportamiento de DeepSeek Sparse Attention.
- Calibracion de enrutamiento de expertos: ejecutar `mako_calibrate` con el sidecar para ajustar el perfil de enrutamiento antes de servir, mejorando la localidad de cache de expertos.
- Despliegue con control de enrutamiento: ajustar `--miss-penalty` (0.1 por defecto, 0.05 o 0 para enrutamiento mas estricto) segun el equilibrio deseado entre velocidad y exactitud de seleccion de expertos.
- Adaptacion a sesiones propias: activar `--learn` en `mako_serve` para que la cache residente de expertos se adapte a los patrones de uso reales.
- Experimentacion con ablacion en tiempo de ejecucion: usar `--decensor --ablate-mode project-pos` para ablacion de direccion de rechazo durante la inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM adicional para el sidecar: aproximadamente 0,84 GiB en disco y en memoria al cargar el fichero Q8_0 (904.810.816 bytes), mas la sobrecarga de los tensores F32 de `k_norm`.
- VRAM total: dominada por el GGUF principal de DeepSeek-V3.2; en el ejemplo de la model card se usa `DeepSeek-V3.2-UD-IQ2_M` en 5 shards, cuyo requisito no se detalla en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada; el modelo base DeepSeek-V3.2 requiere hardware de clase servidor, pero no se especifican modelos concretos.
- Cabe en GPU consumer: no disponible; no hay datos sobre viabilidad en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: mako (`mako_calibrate` y `mako_serve`), con soporte explicito de `--indexer`, `--miss-penalty`, `--ctx`, `--decensor`, `--ablate-mode` y `--learn`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card solo indica cualitativamente que la atencion dispersa mantiene rapidos el prefill y el decode en contextos largos frente a la atencion densa O(N^2).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V3.2-DSA-Indexer-GGUF (este) | Sidecar de indexer DSA en GGUF | 851.524.864 | Top-k 2048 claves; ctx de ejemplo 131072 | MIT | Hugging Face (skafte) |
| `unsloth/DeepSeek-V3.2-GGUF` | GGUF completo de DeepSeek-V3.2 sin tensores del indexer | No disponible en esta ficha | No disponible | No disponible | Hugging Face (mencionado en la model card) |
| `deepseek-ai/DeepSeek-V3.2` | Modelo base completo | No disponible en esta ficha | No disponible | No disponible | Hugging Face (modelo base declarado) |

No se dispone de datos de rendimiento ni de especificaciones detalladas de las alternativas en la informacion proporcionada, por lo que la comparativa se limita a tipo de artefacto, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un modelo autonomo: sin un GGUF completo de DeepSeek-V3.2 y el motor mako no puede ejecutarse ni generar texto.
- Solo es compatible con el formato y las claves de tensor esperadas por mako (`blk.{0..60}.indexer.*`); otros motores de inferencia no estan soportados segun la informacion disponible.
- La licencia MIT del sidecar no implica necesariamente que los pesos derivados del modelo base puedan usarse bajo esos terminos; deben revisarse las condiciones de `deepseek-ai/DeepSeek-V3.2`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria publicada.
- La extraccion parte de pesos FP8 E4M3 desquantizados y empaquetados a Q8_0, por lo que puede introducir diferencias numericas frente al indexer original en BF16/FP8.
- El uso de atencion dispersa top-k = 2048 implica que las claves fuera de la seleccion no se atienden; en tareas que requieran recuperacion exacta de informacion muy dispersa en el contexto puede haber perdida de calidad frente a atencion densa.
- No hay informacion sobre sesgos, riesgo de alucinacion ni cobertura idiomatica propia; esos aspectos dependen del modelo base DeepSeek-V3.2.
- Los parametros `--miss-penalty` y `--learn` afectan al equilibrio entre velocidad y exactitud de enrutamiento de expertos; valores por defecto pueden no ser optimos para cargas de trabajo concretas.

## Enlaces

- Hugging Face: https://huggingface.co/skafte/DeepSeek-V3.2-DSA-Indexer-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V3.2
- Motor mako: https://github.com/jhanssen/mako
- GGUF de referencia mencionado: `unsloth/DeepSeek-V3.2-GGUF` (sin URL en la informacion proporcionada)
