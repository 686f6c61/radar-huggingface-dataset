# Sglvn/legal-vinai-en2vi-v2

## Resumen

legal-vinai-en2vi-v2 es un modelo de traducción automática neuronal especializado en documentos legales del par inglés-vietnamita, desarrollado por el usuario Sglvn. Se trata de un fine-tuning de `vinai/vinai-translate-en2vi-v2` (el sistema de traducción vietnamita presentado en INTERSPEECH 2022) realizado sobre un corpus legal propio denominado `en-vi-train.csv`, que abarca siete dominios legales y utiliza una partición `StratifiedGroupKFold` sin fugas de datos.

El modelo emplea una arquitectura mbart (transformer encoder-decoder mBART) con 423.199.744 parámetros totales, lo que lo sitúa en la categoría de modelos compactos (< 3B) aptos para despliegue en hardware moderado. Su relevancia radica en la especialización vertical: frente a modelos de traducción generalistas, está ajustado específicamente al registro jurídico en la dirección inglés → vietnamita.

El autor reporta una puntuación SacreBLEU (13a) de 72.89 en validación, un valor alto condicionado al dominio y al conjunto de datos de evaluación del propio autor. El modelo se distribuye en formato safetensors bajo licencia GNU AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mbart (transformer encoder-decoder) |
| Parametros totales | 423.199.744 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (origen), vi (destino) |
| Licencia | GNU AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `vinai/vinai-translate-en2vi-v2`, un sistema de traducción de la familia mBART (transformer encoder-decoder con mecanismo de atención completo), y ha sido ajustado mediante fine-tuning sobre `en-vi-train.csv`. El conjunto de entrenamiento cubre siete dominios legales y se ha particionado con `StratifiedGroupKFold`, una estrategia que agrupa muestras relacionadas para evitar fugas entre entrenamiento y validación, algo crítico en corpus legales con documentos derivados o repetidos.

La model card cita como referencia el paper "A State-of-the-Art Translation System for Vietnamese" (INTERSPEECH, 2022) de Nguyen et al., que describe el sistema base. La única métrica reportada es SacreBLEU (13a) sobre validación: 72.89, con firma `BLEU|True = 72.89 93.5/81.1/71.1/63.0 (BP = 0.955 ratio = 0.956 hyp_len = 809865 ref_len = 847262)`. No se detalla el número de tokens de entrenamiento, la composición exacta del dataset por dominio ni si se aplicaron técnicas de RLHF, DPO u otras.

Un detalle operativo importante: es necesario fijar `decoder_start_token_id` al token del idioma destino (`vi_VN`) para que la generación funcione correctamente, ya que el modelo reutiliza el esquema multilingüe de mBART.

## Capacidades

- Traducción automática inglés → vietnamita especializada en documentos legales.
- Cobertura de siete dominios legales según el autor (no se enumeran los dominios concretos).
- Generación autoregresiva con token de inicio de decodificador configurable (`vi_VN`).
- Compatible con el pipeline `translation` de Hugging Face Transformers.
- No soporta direcciones distintas a en → vi (el modelo es unidireccional por fine-tuning).
- No hay soporte de tool calling, agentes, visión, audio ni modo de razonamiento.
- No se reporta capacidad de razonamiento multi-paso ni de instrucciones conversacionales.

## Casos de uso

- Traducción de contratos: el modelo traduce cláusulas y condiciones de contratos en inglés al vietnamita con terminología jurídica, aprovechando el fine-tuning sobre dominios legales.
- Localización de legislación y normativa: permite convertir textos reguladores en inglés a vietnamita para equipos de cumplimiento normativo que operan en Vietnam.
- Asistencia a despachos jurídicos transnacionales: traducción preliminar de correspondencia legal y documentos de descubrimiento en inglés hacia vietnamita para revisión humana posterior.
- Procesamiento de corpus legales para minería de información: como etapa de preprocesado en pipelines de búsqueda o análisis jurídico multilingüe.
- Traducción de escritos procesales y demandas: conversión rápida de borradores y escritos presentados en inglés para abogados vietnamitas que necesitan una primera versión.
- Integración en herramientas de gestión documental: el modelo puede formar parte de un servicio de traducción batch sobre conjuntos de documentos legales internos, dado su tamaño compacto (423M parámetros).

## Benchmarks y rendimiento

| Metrica | Valor | Detalles |
|---|---|---|
| SacreBLEU (13a), validacion | 72.89 | `BLEU\|True = 72.89 93.5/81.1/71.1/63.0 (BP = 0.955 ratio = 0.956 hyp_len = 809865 ref_len = 847262)` |
| Conjunto de evaluacion | Validacion propia `en-vi-train.csv` (StratifiedGroupKFold) | No hay evaluación sobre benchmarks externos |

No se han publicado resultados adicionales sobre benchmarks estándar (WMT u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada en fp32: aproximadamente 1,7 GB de pesos (423M parámetros × 4 bytes).
- VRAM estimada en fp16/bf16: en torno a 0,9 GB de pesos, más activaciones.
- VRAM estimada en 8-bit: aproximadamente 0,5 GB de pesos.
- Cabe sin problemas en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, y también en CPU para traducciones de documento con baja concurrencia.
- Opciones de despliegue: Hugging Face Transformers (pipeline `translation`), vLLM (si se adapta el modelo, aunque es transformer encoder-decoder estándar), TGI con soporte seq2seq, y `torch.compile` para aceleración en producción.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sglvn/legal-vinai-en2vi-v2 | 423M | no disponible | en → vi (legal) | AGPL-3.0 | Hugging Face |
| vinai/vinai-translate-en2vi-v2 | ~423M (base) | no disponible | en → vi (general) | no disponible | Hugging Face |
| Helsinki-NLP/opus-mt-en-vi | ~75M | ~512 tokens | en → vi (general) | no disponible | Hugging Face |
| VietAI/envit5-translation | ~275M (base T5) | ~512 tokens | en ↔ vi | no disponible | Hugging Face |

Los datos de licencia y contexto de los modelos comparables no están reflejados en la información consultada y deben verificarse antes de su uso en producción.

## Limitaciones y advertencias

- Modelo unidireccional en → vi; no traduce vi → en ni otros pares de idiomas.
- SacreBLEU de 72.89 medido sobre la validación del propio dataset de fine-tuning, lo que puede sobreestimar el rendimiento sobre textos legales fuera de distribución.
- No hay evaluación publicada en conjuntos externos (WMT u otros), por lo que la capacidad de generalización es desconocida.
- Riesgo de alucinación en terminología jurídica especializada, fechas, números y nombres propios, habitual en modelos de traducción neuronal.
- Sesgos potenciales asociados al dominio y la distribución del corpus legal de entrenamiento, no documentados.
- La licencia GNU AGPL-3.0 es copyleft fuerte: impone obligaciones de liberación de código fuente derivado, especialmente relevantes si el modelo se ofrece como servicio en red. No apta para uso comercial cerrado sin revisión legal.
- La ausencia de especificación de `decoder_start_token_id` correcta provoca salidas incorrectas; hay que configurar `vi_VN` en la inferencia.
- Longitud de contexto no documentada; textos legales muy largos pueden requerir segmentación previa.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que refleja una adopción mínima y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sglvn/legal-vinai-en2vi-v2
- Modelo base (vinai/vinai-translate-en2vi-v2): https://huggingface.co/vinai/vinai-translate-en2vi-v2
- Licencia GNU AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.txt
- Paper de referencia (INTERSPEECH 2022): "A State-of-the-Art Translation System for Vietnamese" (Nguyen et al.). Enlace al repositorio del paper no disponible en la información consultada.
