# Tiruse/CL2640-GGUF

## Resumen

CL2640 es un modelo de lenguaje de 8.953.803.264 parámetros (aproximadamente 9B) publicado por el usuario Tiruse bajo el paraguas de la familia de pesos abiertos CX2645. Se trata de una derivación del modelo Qwen/Qwen3.5-9B de Alibaba, distribuida en formato GGUF y sometida a un proceso de "abliteration" que elimina los mecanismos de rechazo del modelo base, dando lugar a una variante sin censura (uncensored). La licencia declarada es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo se distribuye exclusivamente como texto (se han eliminado los pesos de visión del VLM nativo) para maximizar el margen de VRAM en GPUs de consumo. La arquitectura declarada es `qwen3_5_dense_hybrid` con variante `native_vlm`, es decir, un transformer denso híbrido derivado de un modelo multimodal original. El autor lo posiciona en la "Lightweight Speed Tier" (categoría ligera de velocidad) y ofrece cuantizaciones Q5_K_M y Q6_K optimizadas con imatrix.

La relevancia actual del modelo radica en su enfoque en despliegue local eficiente: con una ventana de contexto de 32.768 tokens y una estimación de ~7,7 GB de VRAM (pesos más caché KV en Q8_0), está pensado para ejecutarse en GPUs de consumo de 16 GB como la AMD RX 9060 XT, usando runtimes Vulkan o ROCm en LM Studio. Es un modelo de nicho orientado a usuarios que priorizan velocidad, ausencia de censura y compatibilidad con hardware asequible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_dense_hybrid` (`native_vlm`, denso híbrido) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (según instrucciones de despliegue) |
| Tipos de cuantizacion | Q5_K_M, Q6_K (GGUF, optimizadas con imatrix) |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / LM Studio) |

## Arquitectura y entrenamiento

La arquitectura declarada es `qwen3_5_dense_hybrid`, una variante densa híbrida derivada del modelo base Qwen/Qwen3.5-9B, que originalmente es un VLM nativo (`native_vlm`). En esta distribución se han eliminado los pesos de visión para dejar un modelo solo de texto, con el objetivo explícito de reducir el consumo de VRAM y mantener el despliegue por debajo de los 16 GB. El término "híbrido" sugiere una combinación de capas de atención estándar con mecanismos de atención lineal u otros componentes eficientes, aunque la model card no detalla la proporción ni el esquema exacto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO sobre el modelo base. El proceso de "abliteration" (eliminación de direcciones de rechazo en el espacio de activaciones) se aplicó para producir la variante uncensored, pero no se documentan los detalles metodológicos ni el impacto en las capacidades originales. Las cuantizaciones GGUF se generaron con imatrix, una técnica de cuantización consciente de la importancia de los pesos que mejora la fidelidad en cuantizaciones bajas.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat Jinja embebida.
- Modo de razonamiento (thinking mode) soportado nativamente mediante etiquetas think en la plantilla de chat.
- Modelo sin censura (abliterated): no aplica rechazos por defecto ante contenido sensible, dentro de los límites del modelo base.
- Capacidades multilingües limitadas a coreano e inglés según la model card.
- No soporta visión: los pesos del VLM original fueron eliminados deliberadamente.
- Compatible con llama.cpp y LM Studio, incluido endpoints compatibles (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente; el modo thinking facilita cadenas de razonamiento.

## Casos de uso

- Asistente conversacional local sin censura: el modelo puede mantener diálogos multi-turno de hasta 32K tokens de contexto en hardware de consumo, útil para usuarios que necesitan respuestas sin filtros editoriales en entornos privados.
- Despliegue en GPU de 16 GB: con ~7,7 GB de VRAM estimada (Q5_K_M o Q6_K más caché KV Q8_0), encaja en tarjetas como la AMD RX 9060 XT, permitiendo inferencia local rápida sin depender de la nube.
- Generación de texto en coreano e inglés: adecuado para aplicaciones bilingües coreano-inglés, como traducción asistida o redacción de contenido en ambos idiomas.
- Prototipado rápido en LM Studio: la plantilla de chat Jinja embebida y el soporte de Flash Attention y cuantización de caché KV facilitan la puesta en marcha en Windows con Vulkan o ROCm.
- Razonamiento con modo thinking: para tareas que requieren cadenas de razonamiento explícitas (problemas lógicos, análisis paso a paso) en un modelo ligero y veloz.
- Investigación sobre alineación y abliteration: como objeto de estudio para analizar cómo la eliminación de direcciones de rechazo afecta al comportamiento del modelo base Qwen3.5-9B.
- Fine-tuning posterior sobre base Apache 2.0: la licencia permisiva permite adaptar el modelo a dominios específicos y redistribuirlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~7,7 GB en total (pesos Q5_K_M/Q6_K más caché KV de 32K en Q8_0), según el autor.
- GPU objetivo declarada: AMD RX 9060 XT de 16 GB (Windows, techo de ~14,5 GB de VRAM).
- Cabe en GPUs de consumo de 16 GB; no se documenta su comportamiento en tarjetas de 8 GB o 12 GB.
- Runtimes soportados: LM Studio con Vulkan o ROCm, llama.cpp; se recomienda activar Flash Attention y cuantización de caché KV Q8_0.
- Latencia y throughput: no disponibles; el autor lo clasifica como "Lightweight Speed Tier" sin cifras concretas.
- Compatible con endpoints (tag `endpoints_compatible`), lo que facilita su integración en servidores de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CL2640 (este) | ~9B | 32.768 | Apache 2.0 | GGUF (Q5_K_M, Q6_K) | Abliterated, solo texto, ko/en |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | Apache 2.0 | safetensors | VLM nativo, con censura, multilingüe |
| Alternativas de ~9B abliterated | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables |

La comparación directa con otras variantes abliterated de la misma familia no está disponible en la información proporcionada. El principal punto de referencia es el modelo base Qwen3.5-9B, del que CL2640 hereda arquitectura y parámetros pero del que difiere en la eliminación de visión, la cuantización GGUF y la ausencia de rechazos.

## Limitaciones y advertencias

- Modelo abliterated: la eliminación de mecanismos de rechazo puede degradar la coherencia en temas sensibles y aumentar el riesgo de contenido dañino; no se han documentado evaluaciones de seguridad.
- Riesgo de alucinación: inherente a modelos de ~9B; no hay benchmarks publicados que permitan cuantificarlo.
- Idiomas limitados a coreano e inglés; el rendimiento en castellano no está garantizado ni documentado.
- Contexto de 32K tokens: aunque soportado, el rendimiento en ventanas largas no está validado con benchmarks.
- Sin capacidades de visión a pesar de derivar de un VLM; los pesos visuales fueron eliminados.
- Licencia Apache 2.0 permisiva para uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterated en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni reportes de uso real.
- Fecha de creación futura (2026-12-09) en los metadatos: posible inconsistencia que conviene verificar antes de confiar en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Tiruse/CL2640-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
