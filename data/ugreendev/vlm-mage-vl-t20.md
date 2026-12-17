# UGREENDEV/VLM-Mage-VL-T20

## Resumen

VLM-Mage-VL-T20 es una conversión cuantizada del modelo visión-lenguaje microsoft/Mage-VL, publicada por UGREENDEV en formato RKNN para ejecutarse en el chip NPU RK1828. El repositorio no distribuye los pesos originales en safetensors ni GGUF para GPU, sino artefactos compilados para el runtime RKNN v1.1.0, lo que lo convierte en un despliegue de borde (edge) específico para hardware Rockchip.

La configuración disponible es única: Mage-VL-384x384-w4a16-8-15360, con resolución de visión de 384x384, cuantización w4a16 tanto en el codificador visual como en el LLM, 8 núcleos NPU para cada componente y una longitud de contexto de 15 360 tokens con KVCache en fp16. El repositorio ocupa 3,5 GB.

Su relevancia radica en que permite llevar un VLM conversacional a placas con NPU RK1828 sin necesidad de GPU, con verificación de integridad mediante SHA-256 y una licencia Apache 2.0 heredada del modelo base. Está dirigido a desarrolladores de sistemas embebidos que necesitan inferencia multimodal local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM (codificador visual + LLM) convertido a RKNN; arquitectura interna del modelo base no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 15 360 tokens (LLM) |
| Tipos de cuantización | w4a16 en visión y en LLM; KVCache en fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (runtime v1.1.0), con config.json y SHA256SUMS |

## Arquitectura y entrenamiento

El modelo es una conversión del VLM microsoft/Mage-VL a formato RKNN, orientada al chip RK1828. La configuración publicada fija la entrada visual a 384x384 píxeles y aplica cuantización w4a16 (pesos de 4 bits, activaciones de 16 bits) tanto al codificador de visión como al LLM, repartiendo la carga en 8 núcleos NPU por componente. La KVCache se mantiene en fp16 para preservar precisión en la generación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF o DPO. Tampoco se detallan innovaciones técnicas del modelo original más allá de su naturaleza visión-lenguaje. La model card se limita a documentar el proceso de conversión, descarga, verificación de checksums y requisitos de compatibilidad con el runtime RKNN v1.1.0 y el driver correspondiente.

## Capacidades

- Generación de texto condicionada a imagen (pipeline image-text-to-text).
- Comprensión de imágenes a resolución 384x384.
- Conversación multi-turno, según la etiqueta conversational del repositorio.
- Razonamiento multimodal básico derivado del modelo base Mage-VL.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión adicional o audio: no disponible.

## Casos de uso

- Inspección visual en dispositivos de borde: el modelo puede analizar imágenes de 384x384 en placas con NPU RK1828 para tareas de clasificación, descripción o respuesta a preguntas sobre la imagen, sin depender de una GPU.
- Asistentes conversacionales embebidos: con 15 360 tokens de contexto y KVCache en fp16, puede mantener diálogos multi-turno sobre contenido visual en kioscos, paneles industriales o terminales de atención.
- Control de calidad en línea de producción: integrado en un sistema Rockchip, permite verificar piezas o detectar anomalías visuales en tiempo real con cuantización w4a16 que reduce el consumo de memoria.
- Accesibilidad en dispositivos locales: descripción de escenas o lectura de documentos para usuarios con discapacidad visual en hardware de bajo consumo.
- Automatización de inventario y logística: reconocimiento y descripción de productos a partir de capturas de cámara en dispositivos portátiles con NPU.
- Documentación técnica asistida: extracción de información de diagramas o capturas en flujos de trabajo locales, con verificación de integridad SHA-256 para despliegues reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Chip obligatorio: RK1828 (NPU Rockchip). No es ejecutable en GPU convencional con este formato.
- Runtime: RKNN Runtime v1.1.0 y driver compatible; verificar con `rknn-smi -v`.
- Memoria: el repositorio ocupa 3,5 GB; el consumo en NPU depende de la configuración w4a16 y de la KVCache fp16 para 15 360 tokens.
- Núcleos NPU: 8 para visión y 8 para LLM.
- GPU consumer: no aplica; el modelo no se distribuye en GGUF ni safetensors para CUDA.
- Opciones de despliegue: runtime RKNN en RK1828; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VLM-Mage-VL-T20 | no disponible | 15 360 | RKNN (RK1828) | Apache 2.0 | Hugging Face |
| microsoft/Mage-VL (base) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros VLM de borde en RKNN | no disponible | no disponible | RKNN | variable | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de parámetros ni benchmarks de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Exclusivo para RK1828: no funciona en GPU ni en otras NPU sin reconversión.
- Requiere RKNN Runtime v1.1.0 y driver coincidente; versiones distintas pueden fallar.
- Resolución visual fija de 384x384, lo que limita el detalle en imágenes de alta resolución.
- Cuantización w4a16 puede degradar la precisión respecto al modelo base en tareas sensibles.
- Riesgo de alucinación inherente a los VLM; no se han publicado evaluaciones de fiabilidad.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- Licencia Apache 2.0, pero el uso queda sujeto también a los términos del modelo base, RKNN Toolkit y RKNN Runtime.
- Verificar SHA-256 antes del despliegue; usar todos los ficheros de la configuración juntos.
- Sin datos de benchmarks, latencia ni throughput para planificar producción.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/VLM-Mage-VL-T20
- Modelo base: https://huggingface.co/microsoft/Mage-VL
