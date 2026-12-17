# UGREENDEV/RK1828-LLM-LFM2.5-2.6B

## Resumen

UGREENDEV/RK1828-LLM-LFM2.5-2.6B es una conversión a formato RKNN del modelo LiquidAI/LFM2.5-2.6B, publicada por UGREENDEV para su ejecución en el chip NPU RK1828. El repositorio no contiene los pesos originales en safetensors ni GGUF, sino un paquete de despliegue compilado para el runtime RKNN v1.1.0, con una única configuración disponible cuantizada en w4a16 (pesos de 4 bits, activaciones de 16 bits) sobre 8 núcleos NPU.

El modelo base, LFM2.5-2.6B, es un LLM de aproximadamente 2.600 millones de parámetros desarrollado por Liquid AI, orientado a generación de texto y conversación. Esta conversión mantiene la ventana de contexto de 122.880 tokens (120k) con KVCache en fp16, lo que la hace relevante para escenarios de inferencia en dispositivo (edge) con contextos largos sobre hardware con NPU dedicada.

El interés práctico de esta ficha reside en que documenta un caso de cuantización y compilación para NPU específica: no es un modelo entrenado desde cero, sino un artefacto de despliegue cuyo rendimiento depende del runtime, del driver y del chip RK1828. El repositorio ocupa 2,2 GB y registra 206 descargas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base LiquidAI/LFM2.5-2.6B) |
| Parámetros totales | 2,6 mil millones (según nombre del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | 122.880 tokens (120k) |
| Tipos de cuantización | w4a16 (pesos 4 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible |
| Licencia | other (licencia del modelo base en `LICENSE`; aplican además los términos de RKNN Toolkit y RKNN Runtime) |
| Formato de pesos | RKNN (paquete compilado para runtime RKNN v1.1.0); el tag del repositorio incluye gguf y rknn |
| Modelo base | LiquidAI/LFM2.5-2.6B |
| Runtime requerido | RKNN Runtime v1.1.0 |
| Chip soportado | RK1828 |
| Núcleos NPU | 8 |
| KVCache | fp16 |
| Directorio de configuración | `LFM2.5-2.6B-w4a16-8-122880` |
| Tamaño del repositorio | 2,2 GB |
| Pipeline | text-generation |
| Revisiones | v1.1.0 |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: se limita a indicar que se trata de una conversión RKNN de LiquidAI/LFM2.5-2.6B con relación `quantized` respecto al original. Por tanto, los detalles de arquitectura (tipo de transformer, mecanismos de atención, datos de entrenamiento, número de tokens, uso de RLHF o DPO) no están disponibles en la información proporcionada y deben consultarse en la ficha del modelo base.

Lo que sí documenta el repositorio es la cadena de compilación: el modelo se empaqueta para el runtime RKNN v1.1.0 con cuantización w4a16, distribuido en 8 núcleos NPU del chip RK1828, con KVCache en fp16 y una ventana de contexto de 122.880 tokens. El paquete incluye un `config.json` con el manifiesto de ficheros y un `SHA256SUMS` para verificar la integridad de la descarga antes del despliegue. No se mencionan innovaciones técnicas propias de esta conversión más allá de la propia cuantización y del reparto en núcleos NPU.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Ventana de contexto de 122.880 tokens, adecuada para documentos largos y diálogos extensos.
- Ejecución en NPU RK1828 mediante RKNN Runtime v1.1.0, con 8 núcleos y KVCache en fp16.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional en dispositivo edge: el modelo puede gestionar diálogos multi-turno con hasta 122.880 tokens de contexto sobre un chip RK1828, lo que permite mantener historiales largos sin salir del dispositivo y sin depender de la nube.
- Procesamiento de documentos extensos en local: con 120k tokens de ventana y KVCache en fp16, es viable resumir o extraer información de contratos, informes o manuales completos en un equipo con NPU RK1828.
- Despliegue en hardware embebido con NPU dedicada: la cuantización w4a16 y el reparto en 8 núcleos NPU reducen el consumo de memoria y aprovechan la aceleración del chip, útil en dispositivos con restricciones térmicas y de energía.
- Prototipado de aplicaciones de texto en el borde de la red: al ser compatible con endpoints y con el pipeline `text-generation`, puede integrarse en servicios locales que expongan una API compatible con los clientes habituales.
- Verificación de integridad en pipelines de despliegue: el repositorio incluye `SHA256SUMS` y un manifiesto `config.json`, de modo que un pipeline de CI/CD puede comprobar los ficheros antes de instalar el modelo en el dispositivo.
- Evaluación comparativa de cuantización: sirve como referencia para medir el impacto de w4a16 frente al modelo base en tareas de generación de texto, siempre que se disponga de una placa RK1828 para ejecutarlo.
- Chat local con contexto largo en escenarios de privacidad: al ejecutarse íntegramente en el dispositivo, los datos del usuario no abandonan el hardware, lo que encaja en aplicaciones con requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Chip obligatorio: RK1828; el repositorio declara explícitamente que solo soporta este chip.
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; la versión del lado del dispositivo se comprueba con `rknn-smi -v` antes de ejecutar.
- Núcleos NPU utilizados: 8.
- VRAM/RAM estimada: no disponible; el repositorio ocupa 2,2 GB y la cuantización es w4a16, pero no se publica una cifra de memoria en ejecución.
- GPU recomendadas: no aplica; el artefacto está compilado para NPU RK1828, no para GPU.
- Compatibilidad con GPU de consumo: no disponible; no se documenta ejecución en GPU.
- Opciones de despliegue: RKNN Runtime v1.1.0 sobre RK1828; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles.
- Verificación previa: ejecutar `sha256sum -c SHA256SUMS` en el directorio de configuración y desplegar solo si todas las entradas devuelven `OK`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UGREENDEV/RK1828-LLM-LFM2.5-2.6B | 2,6 mil millones (base) | 122.880 tokens | RKNN (w4a16) | other | Hugging Face, 206 descargas |
| LiquidAI/LFM2.5-2.6B | 2,6 mil millones | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (modelo base referenciado) |
| Alternativas de ~2-3B en GGUF | no disponible | no disponible | GGUF | no disponible | no disponible |

La comparación directa con otras alternativas de la misma categoría no está disponible en la información proporcionada. El único punto de referencia documentado es el modelo base LiquidAI/LFM2.5-2.6B, del que este repositorio es una conversión cuantizada para NPU.

## Limitaciones y advertencias

- Dependencia estricta del hardware: solo funciona en RK1828 con RKNN Runtime v1.1.0 y el driver correspondiente; no es un paquete portable a GPU ni a CPU.
- Licencia restrictiva: la licencia es `other` y remite al `LICENSE` del modelo base; además aplican los términos del RKNN Toolkit y del RKNN Runtime. Es necesario revisar ambos antes de cualquier uso comercial.
- Idiomas no declarados: el repositorio no especifica qué idiomas soporta el modelo, por lo que no se puede asumir cobertura multilingüe.
- Sin benchmarks publicados: no hay datos de MMLU, HumanEval, GSM8K ni similares para esta conversión, de modo que el impacto de la cuantización w4a16 frente al modelo base no está cuantificado.
- Riesgo de alucinación: no disponible en la información proporcionada; debe evaluarse empíricamente sobre el modelo base.
- Sesgos conocidos: no disponible en la información proporcionada.
- Integridad de los ficheros: es obligatorio verificar `SHA256SUMS` antes del despliegue y usar conjuntamente los ficheros del directorio de configuración seleccionado.
- Contexto largo: aunque se declaran 122.880 tokens, no se documenta el rendimiento real ni el consumo de memoria con secuencias de esa longitud.
- Estado del repositorio: 0 likes y 206 descargas en el momento de la consulta, lo que indica una adopción limitada y poca validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/UGREENDEV/RK1828-LLM-LFM2.5-2.6B
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Documentación de configuración (inglés): `LFM2.5-2.6B-w4a16-8-122880/README.md`
- Documentación de configuración (chino): `LFM2.5-2.6B-w4a16-8-122880/README_CN.md`
- Manifiesto de configuración: `LFM2.5-2.6B-w4a16-8-122880/config.json`
- Sumas de verificación: `LFM2.5-2.6B-w4a16-8-122880/SHA256SUMS`
- Licencia del modelo base: `LICENSE` en la raíz del repositorio
- Descarga por revisión: `hf download UGREENDEV/LLM-LFM2.5-2.6B-T20 --revision v1.1.0 --local-dir ./LLM-LFM2.5-2.6B-T20`
