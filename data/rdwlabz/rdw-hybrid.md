# RDWLabz/RDW-Hybrid

## Resumen

RDW-Hybrid es un registro de integración y documentación del motor de inferencia nativo en Rust denominado RDW Strata (`rdwqwen4`), perteneciente a la pila RDW Hybrid de RDWLabz. El repositorio no aloja pesos ni binarios del motor: documenta cómo el worker en Rust (revisión `9b16cd6`) sirve al modelo RDW-Nitro-35B-A3B R11 sobre una única GPU RTX 5090, con decodificación especulativa DFlash2, caché KV en INT8, encoder de visión y bancos de adaptadores especializados cargados como carriles seleccionables.

El modelo servido pertenece a la familia Qwen4-35B-A3B, un transformer Mixture-of-Experts de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token (denominación A3B), con una ventana de contexto declarada de 262.144 posiciones. La relevancia de esta ficha radica en que documenta un stack de inferencia alternativo orientado a alto rendimiento en hardware de consumo profesional, con métricas verificadas de 420,9 tok/s en decodificación de un solo flujo.

La licencia es RDW Commercial License 1.0, gratuita para investigación y para organizaciones con ingresos anuales inferiores a 10 millones de dólares, con licencia comercial de pago por encima de ese umbral o para uso como servicio alojado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (familia Qwen4-35B-A3B) con encoder de visión MoE local |
| Parametros totales | 35.000 millones (denominación 35B-A3B) |
| Parametros activos | aproximadamente 3.000 millones (denominación A3B) |
| Longitud de contexto | 262.144 posiciones, incluyendo una reserva de ocho tokens |
| Tipos de cuantizacion | IQ (backend CUDA Qwen4_fast IQ); caché KV en INT8; otras cuantizaciones no disponibles |
| Idiomas soportados | inglés (`en`) |
| Licencia | RDW Commercial License 1.0 (con porciones upstream Apache-2.0 y MIT) |
| Formato de pesos | no disponible en este repositorio (no se alojan checkpoints); el modelo base se referencia en RDWLabz/Nitro-35B-A3B-R11 |

## Arquitectura y entrenamiento

El modelo servido es un transformer Mixture-of-Experts de la familia Qwen4-35B-A3B. La línea de linaje documentada es `Egzakta/Kvark-Sparkle-2.0-35B-A3B` (Apache-2.0), derivado de `Qwen4-35B-A3B` (Apache-2.0), con una cabeza de decodificación especulativa DFlash2 procedente de `Qwen4-35B-A3B-Dflash2` (Apache-2.0) y un modelo profesor `DeepSeek-V4.1-Flash-1214` (MIT). No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación técnica principal documentada no está en el entrenamiento sino en el motor de inferencia: el worker en Rust (revisión `9b16cd6`) sobre backend CUDA `Qwen4_fast IQ` incorpora decodificación especulativa DFlash2, caché KV cuantizada en INT8, PLE (probablemente embeddings de posición o de capa) residentes en RAM del host, encoder de visión Qwen4 MoE con actualizaciones de proyección Lens y bancos de adaptadores especializados cargados como carriles seleccionables, cuya elección se reporta en la cabecera `x-nitro-adapter`. El front end es Strata HTTP, compatible con `/v1/chat/completions` de OpenAI.

## Capacidades

- Generación de texto en inglés con ventana de 262.144 posiciones.
- Razonamiento multi-turno y conversación con contexto muy largo (se verificó una recuperación de tres etiquetas con un prompt sintético de 262.112 tokens).
- Procesamiento de visión: entrada de vídeo MP4 con hasta 16 fotogramas muestreados; el audio se omite.
- Decodificación especulativa DFlash2 integrada en el motor para acelerar la generación.
- Selección dinámica de especialistas mediante bancos de adaptadores cargados como carriles.
- Compatibilidad de API con los endpoints de chat completions, streaming, descubrimiento de modelos, Responses, Messages y conteo de tokens.
- Autenticación y semillas reproducibles verificadas en las pruebas documentadas.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Atención al cliente automatizada en inglés: el modelo puede sostener conversaciones multi-turno con contexto de hasta 262.144 tokens, lo que permite incluir historiales extensos o documentación de producto sin truncar.
- Análisis de vídeo corto para control de calidad: el encoder de visión acepta MP4 con hasta 16 fotogramas, útil para inspección de clips breves en pipelines industriales donde el audio no es relevante.
- Procesamiento de documentos largos: la ventana de 262.112 tokens verificados permite resumir o extraer información de contratos, informes o expedientes completos en una sola pasada.
- Servicio de inferencia de alto rendimiento en una sola GPU: con 420,9 tok/s de decodificación en una RTX 5090, es adecuado para prototipos y entornos de desarrollo que necesitan baja latencia sin clúster.
- Evaluación comparativa de motores de inferencia: el repositorio sirve como registro reproducible para comparar el worker Rust con backends como vLLM o llama.cpp sobre el mismo checkpoint.
- Experimentación con adaptadores especializados: los bancos de adaptadores cargados como carriles permiten conmutar comportamientos especializados sin recargar el modelo base, útil en investigación sobre modularidad de adaptadores.
- Integración mediante API compatible con OpenAI: el front end Strata expone endpoints estándar, lo que facilita conectar clientes existentes sin reescribir el código de integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos medidos son de rendimiento del motor:

| Metrica | Resultado | Condiciones |
|---|---|---|
| Decodificacion, flujo unico | 420,9 tok/s | Una RTX 5090 (32 GB), 256 tokens de finalizacion, mediana de tres ensayos |
| Decodificacion, ejecucion en caliente | 388,13 tok/s | Diez respuestas de 256 tokens tras calentamiento, 18 de diciembre de 2026 |
| Contexto | 262.144 tokens | Incluye reserva de ocho tokens; un prompt sintetico de 262.112 tokens recupero tres etiquetas |
| Concurrencia | Clientes en cola | Cuatro, ocho y dieciséis respuestas simultáneas coincidieron con la referencia en serie |

## Requisitos de hardware

- VRAM estimada: no se publica un desglose por cuantización; la única configuración verificada es una RTX 5090 de 32 GB con el modelo 35B-A3B en formato IQ y PLE en RAM del host.
- GPU recomendadas: RTX 5090 (32 GB) es la plataforma de referencia validada; otras GPU no están documentadas.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB según las mediciones. No hay datos para GPU con menos VRAM.
- Opciones de despliegue: motor nativo RDW Strata en Rust con backend CUDA `Qwen4_fast IQ`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 420,9 tok/s en decodificación de flujo único y 388,13 tok/s en ejecución en caliente sobre RTX 5090; sin datos de tiempo hasta el primer token.
- Requiere assets compatibles de modelo, tokenizador, paquete IQ, n-gram y borrador; los binarios y pesos no se distribuyen en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RDW-Hybrid (RDW-Nitro-35B-A3B R11) | 35B totales, ~3B activos | 262.144 | 420,9 tok/s en RTX 5090 (medición del motor) | RDW Commercial 1.0 | Documentación en Hugging Face; pesos en repositorio separado |
| Qwen4-35B-A3B | 35B totales, ~3B activos | no disponible en esta ficha | no disponible | Apache-2.0 | Upstream referenciado |
| Egzakta/Kvark-Sparkle-2.0-35B-A3B | 35B totales, ~3B activos | no disponible en esta ficha | no disponible | Apache-2.0 | Upstream referenciado |

No se dispone de datos de benchmarks que permitan comparar la calidad de RDW-Hybrid frente a Qwen4-35B-A3B o Kvark-Sparkle-2.0-35B-A3B; la comparativa se limita a linaje y licencia.

## Limitaciones y advertencias

- No se implementa batching continuo: la GPU procesa una generación cada vez y los clientes concurrentes se encolan, lo que limita el throughput agregado en producción.
- La compatibilidad fuera de las peticiones probadas no está verificada.
- La visión muestrea hasta 16 fotogramas de MP4 y omite el audio; la precisión temporal no se evaluó.
- El repositorio no distribuye binarios del motor, pesos del modelo, archivos de adaptadores ni instrucciones de instalación.
- El modelo solo declara soporte de inglés; el rendimiento en otros idiomas no está documentado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; los benchmarks de calidad están ausentes.
- Licencia: uso gratuito solo para investigación o para organizaciones con ingresos anuales inferiores a 10 millones de dólares; por encima de ese umbral o para uso como servicio alojado se requiere licencia comercial de pago. Hay que conservar las licencias upstream (Apache-2.0 y MIT) junto a los artefactos correspondientes.
- Las mediciones de rendimiento son de una sola máquina y dependen del motor, la cuantización, la decodificación especulativa y los adaptadores seleccionados; no son una garantía del checkpoint por sí solo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RDWLabz/RDW-Hybrid
- Model card del modelo servido: https://huggingface.co/RDWLabz/Nitro-35B-A3B-R11
- Catálogo de especialistas: https://huggingface.co/RDWLabz/Nitro-Specialists-R11
- Registro en GitHub: https://github.com/RDW-Labz/rdw-nitro
- Licencia: https://huggingface.co/RDWLabz/RDW-Hybrid/blob/main/LICENSE
