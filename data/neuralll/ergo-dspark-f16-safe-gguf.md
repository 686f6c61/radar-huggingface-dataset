# neuralll/Ergo-DSpark-F16-safe-GGUF

## Resumen

Ergo DSpark F16-safe es una cuantización GGUF en Q4_K_M del modelo borrador (draft model) oficial de Amazon para decodificación especulativa sobre su modelo Ergo. Lo publica el usuario neuralll y resuelve un problema concreto de precisión numérica: los valores de atención del modelo original pueden alcanzar aproximadamente 1,9 millones, mientras que los flotantes de 16 bits saturan en 65.504, lo que en la atención CUDA de llama.cpp provoca infinitos y el rechazo masivo de tokens propuestos.

La corrección consiste en reescalar por potencias de dos (4, 8, 16, 16 y 32 según la capa) el tensor `attn_v` hacia abajo y `attn_output` hacia arriba, de modo que ambos factores se cancelan y ningún peso se redondea. Además, 24 tensores pequeños en BF16 se almacenan como F32 exacto porque ciertas operaciones del grafo no admiten BF16. El resultado declarado por el autor es de 85 tokens aceptados de 143 propuestos en un prompt corto de C++, sin que se trate de un benchmark formal.

El modelo cuenta con 3.238.110.721 parámetros según los metadatos del Hub, ocupa 3,8 GB en el repositorio y se distribuye bajo la licencia Amazon Ergo Open-Weights License. Su relevancia radica en que permite usar decodificación especulativa con Ergo en GPUs sin configuraciones especiales de caché.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo borrador para decodificación especulativa sobre Ergo) |
| Parametros totales | 3.238.110.721 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (este repositorio); el modelo base dispone de BF16 y Q8_0 en Firworks/Ergo-dspark-GGUF |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo borrador ni sobre su proceso de entrenamiento en la información proporcionada. Por los tags y la model card se deduce que es un draft model específico de DSpark para el modelo Ergo de Amazon, pensado para proponer tokens que el modelo principal verifica durante la decodificación especulativa.

La modificación técnica documentada afecta únicamente al escalado numérico de los tensores de atención: `attn_v` se divide por potencias de dos (4, 8, 16, 16 y 32 según la capa) y `attn_output` se multiplica por el mismo factor, de forma que el producto neto no cambia y no se introduce redondeo en los pesos. Los 24 tensores pequeños originalmente en BF16 se almacenan en F32 exacto para evitar incompatibilidades del grafo de llama.cpp. El autor no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de tokens como modelo borrador en decodificación especulativa sobre Ergo.
- Integración nativa con llama.cpp mediante el tipo de especulación `draft-dspark`.
- Funcionamiento en GPUs sin necesidad de configurar `-ctkd` ni `-ctvd`.
- Compatibilidad con cachés BF16 en CUDA tras el reescalado de atención.
- Extracción de características (tag `feature-extraction` en el Hub).
- Soporte de endpoints compatibles (tag `endpoints_compatible`).
- Capacidades multilingües: no disponible.
- Tool calling, agentes y razonamiento multi-paso: no disponible como capacidades propias del borrador.

## Casos de uso

- Aceleración de inferencia de Ergo en GPUs consumer: el modelo propone tokens que Ergo verifica, reduciendo el número de pasos de decodificación. Al estar reescalado, funciona en tarjetas como RTX 3090 sin ajustes especiales de caché.
- Despliegue en llama.cpp con `llama-server`: se lanza con `-md Ergo-DSpark-F16-safe-Q4_K_M.gguf --spec-type draft-dspark` junto al modelo principal Ergo, sin flags adicionales de tipo de caché.
- Servidores con GPUs sin soporte de caché BF16: el reescalado evita los infinitos en la atención de 16 bits que en la versión original rechazaban la mayoría de tokens propuestos.
- Evaluación de decodificación especulativa en entornos de investigación: permite medir tasas de aceptación de tokens en prompts de código y comparar con las versiones sin escalar de Firworks.
- Reducción de huella de memoria en pipelines de generación: al estar cuantizado en Q4_K_M y ocupar 3,8 GB, deja más VRAM libre para el modelo principal.
- Pruebas de integración en builds personalizados de llama.cpp: el autor lo validó con el build b19694 de su fork, útil para equipos que mantienen su propia compilación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es anecdótico: 85 de 143 tokens propuestos aceptados en un prompt corto de C++ con Ergo IQ2_XXS en dos RTX 3090. La página de Firworks/Ergo-dspark-GGUF reporta entre un 87 % y un 90 % de aceptación en código ejecutando en CPU con `-ctkd bf16 -ctvd bf16`.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,8 GB para el archivo Q4_K_M, más el espacio de caché KV y el modelo principal Ergo.
- GPU recomendadas: RTX 3090 (configuración probada por el autor con dos unidades), GPUs con soporte CUDA para llama.cpp.
- Cabe en GPU consumer: sí, en tarjetas con al menos 4 GB libres para el borrador, además de lo que requiera el modelo principal.
- Opciones de despliegue: llama.cpp (build con soporte DSpark para Ergo, probado con b19694 del fork de neurall), `llama-server` con `--spec-type draft-dspark`.
- Latencia y throughput: no disponible; no se han publicado mediciones formales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| neuralll/Ergo-DSpark-F16-safe-GGUF | 3.238.110.721 | no disponible | Q4_K_M | amazon-ergo-open-weight-license | Reescalado para evitar overflow de 16 bits en atención CUDA |
| Firworks/Ergo-dspark-GGUF | no disponible | no disponible | BF16, Q8_0, Q4_K_M | amazon-ergo-open-weight-license | Sin escalar; requiere `-ctkd bf16 -ctvd bf16` en CPU; incluye parche para el error `layer input tensor is null` |
| Amazon-FMR/Ergo-dspark | no disponible | no disponible | pesos originales | amazon-ergo-open-weight-license | Modelo borrador oficial de Amazon para Ergo |

## Limitaciones y advertencias

- El dato de aceptación (85/143) procede de un único prompt corto de C++ y el propio autor indica que no es un benchmark.
- Requiere un build de llama.cpp con soporte DSpark para Ergo; las compilaciones estándar pueden no reconocer `--spec-type draft-dspark`.
- El reescalado por potencias de dos está pensado para la atención CUDA de 16 bits de llama.cpp; en otros backends el comportamiento no está documentado.
- Los 24 tensores convertidos a F32 aumentan ligeramente el tamaño frente a una cuantización estricta en BF16.
- La licencia Amazon Ergo Open-Weights License impone condiciones de uso comercial que deben revisarse en `LICENSE.md` antes de desplegar en producción.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación específica del borrador; al ser un draft model, los tokens propuestos siempre pasan por la verificación de Ergo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/neuralll/Ergo-DSpark-F16-safe-GGUF
- Modelo base original: https://huggingface.co/Amazon-FMR/Ergo-dspark
- GGUFs sin escalar: https://huggingface.co/Firworks/Ergo-dspark-GGUF
- Fork de llama.cpp con soporte DSpark: https://github.com/neurall/llama.cpp
