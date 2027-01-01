# WrythmAI/Alok-30B-assistant

## Resumen

Alok-30B-assistant es un modelo borrador (drafter) de decodificación especulativa desarrollado por WrythmAI, diseñado exclusivamente para acelerar la inferencia de su modelo objetivo WrythmAI/Alok-30B. Implementa la arquitectura DFlash-2, un esquema de borrador paralelo que propone bloques de 16 tokens candidatos condicionados por las representaciones ocultas intermedias del modelo objetivo, que luego se verifican en una única pasada forward con muestreo por rechazo exacto. El resultado es una aceleración sin pérdida matemática de la distribución de salida.

El modelo tiene 2.772.159.744 parámetros en pesos completos (5,54 GB en BF16) y no es un modelo generativo autónomo, sino un componente auxiliar que debe emparejarse con Alok-30B. Su relevancia actual reside en que demuestra aceleraciones medidas de hasta 3,07x (220,0 tok/s frente a 71,7 tok/s en solitario) con tasas de aceptación del 26-28 %, manteniendo salidas matemáticamente idénticas a las del modelo objetivo a temperatura 1.0. La licencia Apache 2.0 y el soporte en llama.cpp lo hacen directamente desplegable en entornos de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (5 capas no causales con ventana deslizante de 2.048 tokens) |
| Parámetros totales | 2.772.159.744 |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (ventana deslizante de 2.048 por capa; el contexto lo define el modelo objetivo) |
| Tipos de cuantización | BF16 en este repo; GGUF INT4 Q4_K en WrythmAI/Alok-30B-GGUF (1,88 GB) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 5.544.328.424 bytes); GGUF (INT4 Q4_K) en el repo GGUF |

## Arquitectura y entrenamiento

DFlash-2 es un modelo borrador paralelo de 5 capas no causales con ventana deslizante de 2.048 tokens, dimensión oculta de 6.656 y dimensión FFN de 19.968 con activación SiLU. Utiliza 32 cabezas de query y 8 cabezas KV con head_dim de 128. El bloque de borrador tiene block_size = 16 tokens paralelos y se condiciona mediante taps de estados ocultos del modelo objetivo en las capas [1, 13, 25, 37, 49]. La condición de características emplea conv_kernel_size = 2, conv_group_size = 16, selector_rank = 256 y selector_top_k = 16.

El mecanismo de verificación garantiza la pérdida cero: el modelo objetivo verifica en una sola pasada forward los 16 candidatos mediante muestreo por rechazo exacto contra su propia distribución de logits, y cualquier token que alteraría la distribución se rechaza y se remuestrea directamente desde Alok-30B. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Borrador especulativo paralelo de hasta 16 tokens por paso de verificación.
- Aceleración sin pérdida matemática de la distribución de salida del modelo objetivo (temperatura 1.0).
- Condicionamiento por taps de estados ocultos del modelo objetivo en 5 capas concretas.
- Integración con llama.cpp / llama-server mediante el tipo de especulación draft-dflash2.
- Integración con transformers mediante carga como modelo causal de lenguaje y runtime personalizado.
- Compatibilidad con endpoints de text-generation-inference según los tags del repositorio.
- Soporte de decodificación especulativa con cuantización INT4 del borrador emparejada con cuantizaciones Q8_0, Q6_K, UD-Q4_K_XL y UD-IQ4_XS del modelo objetivo.
- Generación de texto, razonamiento, código o capacidades multilingües: no disponibles (el modelo no es autónomo; hereda las capacidades del modelo objetivo).

## Casos de uso

- Aceleración de agentes de código locales: el borrador se empareja con Alok-30B en llama-server para reducir la latencia de generación en cadenas de razonamiento largas, donde la decodificación está dominada por el ancho de banda de memoria; se miden hasta 220,0 tok/s en MI300X a batch 1.
- Asistentes de escritorio interactivos: para cargas de usuario único, el esquema captura el máximo beneficio de 2,26x a 3,07x al no haber contención por concurrencia entre peticiones.
- Inferencia de baja concurrencia en producción: con tasas de aceptación del 26-28 % y verificación en una sola pasada, el modelo reduce el tiempo por token sin cambiar las salidas, adecuado para servicios con pocos usuarios simultáneos.
- Investigación sobre decodificación especulativa: el repo BF16 permite reproducir y estudiar el mecanismo DFlash-2, inspeccionar friendly la configuración de taps y selector, y desarrollar integraciones personalizadas en PyTorch.
- Despliegue en GPUs con VRAM limitada: el borrador INT4 de 1,88 GB permite añadir aceleración especulativa a un modelo objetivo cuantizado de 15-27 GiB sin multiplicar el consumo de memoria.
- Servicios con integración de text-generation-inference: los tags endpoints_compatible y text-generation-inference indican compatibilidad con despliegues basados en TGI, aunque la aceleración DFlash-2 requiere el runtime específico.

## Benchmarks y rendimiento

Rendimiento medido en AMD Instinct MI300X a batch 1, emparejando con las cuantizaciones del modelo objetivo en WrythmAI/Alok-30B-GGUF:

| Modelo objetivo (GGUF) | En solitario | Con DFlash-2 | Aceleración | Tasa de aceptación |
|---|---:|---:|---:|---:|
| Alok-30B-Q8_0.gguf (27,58 GiB) | 71,7 tok/s | 220,0 tok/s | 3,07x | 27,5 % |
| Alok-30B-Q6_K.gguf (22,26 GiB) | 74,6 tok/s | 217,5 tok/s | 2,92x | 26,0 % |
| Alok-30B-UD-Q4_K_XL.gguf (18,98 GiB) | 81,5 tok/s | 205,7 tok/s | 2,52x | 28,1 % |
| Alok-30B-UD-IQ4_XS.gguf (14,99 GiB) | 95,5 tok/s | 215,8 tok/s | 2,26x | 28,2 % |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para el borrador: 5,54 GB en BF16 (este repo); 1,88 GB en GGUF INT4 Q4_K.
- VRAM total: suma del borrador más el modelo objetivo Alok-30B (14,99-27,58 GiB según cuantización GGUF).
- GPU recomendadas: AMD Instinct MI300X es la plataforma donde se publicaron las mediciones; no se dispone de datos de rendimiento en A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no disponible (la suma del modelo objetivo de 30B y el borrador supera la VRAM de tarjetas consumer habituales salvo en cuantizaciones bajas).
- Opciones de despliegue: llama.cpp y llama-server (tipo draft-dflash2), transformers con runtime personalizado para DFlash-2, text-generation-inference según los tags del repositorio.
- Throughput medido: entre 205,7 y 220,0 tok/s con el borrador frente a 71,7-95,5 tok/s en solitario (MI300X, batch 1). Latencia por token no disponible.
- Ajustes recomendados en llama-server: --spec-draft-n-max 15, -ngld 99, -ngl 99, --jinja, -fa on, -c 32768, --temp 1.0, --top-p 0.95, --top-k 64, --repeat-penalty 1.0.

## Comparativa con modelos similares

No se han publicado comparativas con otros borradores especulativos (modelos drafter tipo EAGLE, Medusa o borradores independientes) en la información disponible. La única comparación proporcionada es frente al modelo objetivo sin aceleración especulativa, mostrada en la tabla de benchmarks.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alok-30B-assistant (DFlash-2) | 2,77B | No disponible (ventana 2.048) | 220,0 tok/s con Q8_0 en MI300X (3,07x) | Apache 2.0 | Hugging Face (93 descargas) |
| Borradores EAGLE / Medusa / otros drafters | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo no es autónomo: sin el modelo objetivo WrythmAI/Alok-30B y el runtime de DFlash-2 no genera texto por sí mismo.
- La aceleración DFlash-2 requiere integración específica (taps de capas [1, 13, 25, 37, 49] y verificación paralela); cargarlo como AutoModelForCausalLM convencional no reproduce el mecanismo de borrador.
- El mayor beneficio se obtiene en decodificación interactiva de usuario único o baja concurrencia; con alta concurrencia la ventaja relativa se reduce.
- Las tasas de aceptación medidas son modestas (26-28 %), por lo que la aceleración depende de la naturaleza del texto generado.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación del borrador; estas propiedades las determina el modelo objetivo.
- Los datos de rendimiento solo se han medido en AMD Instinct MI300X a batch 1 con llama.cpp; no hay mediciones en otras GPUs ni con otros backends.
- Licencia Apache 2.0 permisiva para uso comercial, pero debe verificarse el cumplimiento de la licencia del modelo objetivo y del runtime.
- Repositorio con actividad reciente (actualizado el 30 de diciembre de 2026) y pocas descargas (93), por lo que la robustez en producción no está contrastada.
- Verificar la integridad de los pesos con SHA256SUMS.txt tras la descarga.
- Advertencia para producción: la garantía de pérdida cero es matemática en condiciones de muestreo exacto a temperatura 1.0; otras configuraciones de muestreo o backends podrían no preservarla.

## Enlaces

- Repositorio Hugging Face (borrador BF16): https://huggingface.co/WrythmAI/Alok-30B-assistant
- Modelo objetivo: https://huggingface.co/WrythmAI/Alok-30B
- Repositorio GGUF del modelo objetivo y del borrador INT4: https://huggingface.co/WrythmAI/Alok-30B-GGUF
- Borrador GGUF INT4 Q4_K: https://huggingface.co/WrythmAI/Alok-30B-GGUF/resolve/main/dflash-Alok-30B-INT4-Q4_K.gguf
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Imagen de mediciones de velocidad: assets/alok30b_gguf_dflash2.png (dentro del repositorio Hugging Face)
