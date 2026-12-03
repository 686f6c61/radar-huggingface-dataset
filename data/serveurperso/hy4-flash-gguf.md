# Serveurperso/Hy4-flash-GGUF

## Resumen

Hy4-flash es un modelo multimodal (texto e imagen) de arquitectura Mixture of Experts desarrollado por Tencent, con 218.938.353.741 parámetros totales y aproximadamente 12B parámetros activos por token. Esta ficha describe la versión cuantizada en formato GGUF publicada por el usuario Serveurperso, orientada a su ejecución en llama.cpp master con soporte nativo de la arquitectura `hy_v4_flash` (incluida la visión) desde el pull request #32960.

La particularidad técnica más destacable de estos cuantizados es la gestión de la tabla Engram, una tabla de embeddings por token y por capa que solo se lee mediante `get_rows` y nunca se multiplica matricialmente. Por ese motivo puede mantenerse en RAM del sistema sin penalización de velocidad, lo que permite que cuantizados de un modelo de 220B totales quepan en una única GPU de 96 GB (RTX PRO 6000) manteniendo contextos de hasta 256k tokens con caché KV en q8_0 y cuatro slots paralelos.

El repositorio incluye un conjunto amplio de recetas de cuantización (de Q2_K_L a Q8_0, pasando por IQ3_XXS, IQ4_XS y Q3/Q4/Q5_K), todas generadas con la importance matrix de Xylolabs calculada sobre 125 fragmentos de 512 tokens de `calibration_datav3.txt`. Es relevante ahora porque permite desplegar localmente un modelo MoE multimodal de gran escala en hardware de una sola tarjeta profesional, algo poco habitual en esta categoría de tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer con tabla Engram por capa; arquitectura `hy_v4_flash` en llama.cpp |
| Parametros totales | 218.938.353.741 (aprox. 220B) |
| Parametros activos | 12B (aprox., segun etiqueta 220B-A12B) |
| Longitud de contexto | Hasta 256k tokens verificado en RTX PRO 6000 con caché KV q8_0 y 4 slots paralelos |
| Tipos de cuantizacion | Q8_0, Q6_K_XL, Q5_K_XL, Q5_K_L, Q4_K_XL, Q4_K_L, IQ4_XS_XL, Q3_K_XL, Q3_K_L, IQ3_XXS_XXL, IQ3_XXS_XL, Q2_K_XL, Q2_K_L, BF16 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (license: other) |
| Formato de pesos | GGUF (llama.cpp), con mmproj BF16 separado para visión e imatrix incluida |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts con 220B parámetros totales y 12B activos, lo que implica un enrutado disperso de expertos que reduce el coste computacional por token en comparación con un modelo denso del mismo tamaño. La arquitectura incorpora una tabla Engram, descrita en la model card como una tabla de embeddings por token y por capa que se consulta con `get_rows` (pocas filas por token) y que no participa en multiplicaciones matriciales, de ahí que pueda residir en RAM del sistema sin afectar al throughput. La implementación en llama.cpp requiere el flag `-ot per_layer_token_embd=CPU` para mantener esa tabla fuera de la VRAM.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card del cuantizado tampoco detalla innovaciones de decodificación (especulativa u otras) más allá del soporte de visión mediante el proyector multimodal `mmproj-Hy4-flash-220B-A12B-v1.0-BF16.gguf`. Los cuantizados emplean la importance matrix de Xylolabs, calculada sobre 125 fragmentos de 512 tokens de `calibration_datav3.txt`, y las recetas por tensor están disponibles en `layouts/` para su uso con `llama-quantize --tensor-type-file`.

## Capacidades

- Generación de texto conversacional multi-turno, con pipeline declarado como `image-text-to-text` y tag `conversational`.
- Comprensión de imágenes mediante el proyector multimodal BF16 incluido en el repositorio.
- Razonamiento y generación de código: capacidad esperable por el tamaño del modelo base, aunque no se documentan benchmarks específicos en la información disponible.
- Soporte de tool calling y function calling a través de `llama-server` con el flag `--jinja`, que habilita plantillas de chat compatibles con endpoints.
- Compatibilidad con endpoints: el repositorio incluye el tag `endpoints_compatible`, lo que facilita su integración en servidores compatibles con la API de llama.cpp.
- Procesamiento de contexto largo: hasta 256k tokens con caché KV q8_0 y 4 slots paralelos en una RTX PRO 6000.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional de contexto largo: con 256k tokens de ventana y cuatro slots paralelos, el modelo puede mantener conversaciones multi-turno con documentos extensos adjuntos sin truncar el historial, adecuado para atención al cliente o soporte técnico especializado.
- Análisis de documentos con imágenes: al ser un modelo image-text-to-text, permite procesar capturas, diagramas o escaneos junto con texto, útil en pipelines de extracción de información de facturas, informes o documentación técnica.
- Generación de código en producción: integrado en `llama-server` con `--jinja`, puede exponerse como endpoint compatible con herramientas de CI/CD y asistentes de código que requieran tool calling.
- Despliegue local en una sola GPU de 96 GB: el cuantizado IQ4_XS_XL (86,9 GB en GPU) permite servir un modelo de 220B totales en una RTX PRO 6000 con contexto útil, algo relevante para equipos que no disponen de clústeres multi-GPU.
- Investigación en cuantización: el repositorio incluye `kld_data/`, imatrix y recetas por tensor en `layouts/`, lo que lo convierte en un banco de pruebas para estudiar el impacto de distintas recetas (Q2 a Q8, IQ3/IQ4) sobre un MoE multimodal.
- Servicio de agentes multi-paso: la combinación de tool calling, contexto largo y visión permite construir agentes que consulten APIs, analicen resultados visuales y mantengan estado a lo largo de muchas interacciones.
- Prototipado en máquinas con memoria unificada: los cuantizados Q4_K y Q5_K (97,8 GB y 116,7 GB en GPU respectivamente) están pensados para equipos con memoria unificada grande o configuraciones multi-GPU, útiles para experimentación sin recortar precisión de expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según receta, solo pesos en GPU; la tabla Engram va a RAM):
  - Q2_K_XL / Q2_K_L: 59,9 GB en GPU; Engram de 67,3 GB o 35,6 GB en RAM/SSD respectivamente.
  - IQ3_XXS_XL: 64,9 GB en GPU; Engram de 67,3 GB en RAM.
  - IQ3_XXS_XXL: 72,2 GB en GPU; Engram de 67,3 GB en RAM.
  - Q3_K_XL / Q3_K_L: 76,5 GB en GPU; Engram de 67,3 GB o 43,6 GB en RAM.
  - IQ4_XS_XL: 86,9 GB en GPU; Engram de 67,3 GB en RAM (mejor cuantizado que cabe en una tarjeta de 96 GB).
  - Q4_K_XL / Q4_K_L: 97,8 GB en GPU; Engram de 67,3 GB o 43,6 GB en RAM (no cabe en 96 GB con contexto útil).
  - Q5_K_XL / Q5_K_L: 116,7 GB en GPU; Engram de 67,3 GB o 43,6 GB en RAM.
  - Q6_K_XL: 141,9 GB en GPU; Engram de 67,3 GB en RAM.
  - Q8_0: 165,5 GB en GPU; Engram de 67,3 GB en RAM.
  - BF16: 438,8 GB en cuatro partes.
- GPU recomendadas: RTX PRO 6000 de 96 GB para IQ4_XS_XL y Q3_K_XL con 256k de contexto; configuraciones multi-GPU o memoria unificada grande para Q4_K, Q5_K, Q6_K y Q8_0.
- Cabe en GPU consumer: no. El cuantizado más pequeño (Q2_K_L) requiere 59,9 GB de VRAM más 35,6 GB de Engram en RAM, por encima de cualquier GPU consumer actual.
- Opciones de despliegue: `llama-server` de llama.cpp master (sin fork ni parche), con `--mmproj` para visión, `-ot per_layer_token_embd=CPU` para la tabla Engram, `--jinja` para plantillas de chat y `-ngl 999` para descargar todas las capas en GPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hy4-flash (este, GGUF de Serveurperso) | 220B totales / 12B activos | Hasta 256k verificado | tencent-hy-license | GGUF en HF, llama.cpp master | Multimodal, Engram en RAM, cabe en 96 GB con IQ4_XS_XL |
| AngelSlim/Hy4-flash-GGUF | 220B totales / 12B activos | no disponible | tencent-hy-license | GGUF en HF | Generado para el PR #32517 (cerrado sin fusionar); sin `rope.dimension_sections`, master rechaza visión; IQ2_AH no carga en master |
| Xylolabs/Hy4-flash-GGUF | 220B totales / 12B activos | no disponible | tencent-hy-license | GGUF en HF | Autor de la imatrix reutilizada; también generado para el PR #32517 |
| tencent/Hy4-flash (base) | 220B totales / 12B activos | no disponible | tencent-hy-license | Pesos originales en HF | Modelo base multimodal del que derivan los cuantizados |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE multimodal de ~200B) en la documentación proporcionada.

## Limitaciones y advertencias

- Licencia `tencent-hy-license`: es una licencia "other" que debe revisarse antes de cualquier uso comercial; la model card enlaza al texto completo en el repositorio del modelo base.
- Idiomas soportados no documentados: no hay información sobre cobertura multilingüe, lo que impide garantizar calidad fuera del idioma principal de entrenamiento.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan evaluaciones específicas de fidelidad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Compatibilidad estricta con llama.cpp master: los GGUF de AngelSlim y Xylolabs no siguen el formato de master y fallan al cargar visión o ciertos cuantizados; es imprescindible usar los ficheros de este repositorio con el PR #32960 fusionado.
- Requisito de RAM: la tabla Engram debe residir en RAM del sistema (entre 35,6 GB y 67,3 GB según receta), lo que exige equipos con memoria suficiente además de la VRAM.
- Los cuantizados Q4_K y Q5_K no caben en una tarjeta de 96 GB con contexto útil; requieren múltiples GPU o memoria unificada.
- El cuantizado Q8_0 se generó sin importance matrix (Q8_0 no la utiliza), por lo que su receta difiere del resto.
- No se documentan latencias ni throughput medidos, lo que dificulta planificar dimensionamiento en producción.
- El repositorio ocupa 3815,8 GB, por lo que la descarga completa es inviable en la mayoría de entornos; conviene descargar solo los ficheros necesarios con `hf download`.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Serveurperso/Hy4-flash-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- PR de llama.cpp con soporte `hy_v4_flash`: https://github.com/ggml-org/llama.cpp/pull/32960
- PR previo cerrado sin fusionar: https://github.com/ggml-org/llama.cpp/pull/32517
- Cuantizados alternativos (AngelSlim): https://huggingface.co/AngelSlim/Hy4-flash-GGUF
- Cuantizados alternativos (Xylolabs): https://huggingface.co/Xylolabs/Hy4-flash-GGUF
- Texto de calibración: https://gist.github.com/bartowski1182/eb213dccb3571f863da82e99418f81e8
- Convención de nombres GGUF: https://github.com/ggml-org/ggml/blob/master/docs/gguf.md#gguf-naming-convention
