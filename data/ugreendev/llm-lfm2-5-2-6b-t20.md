# UGREENDEV/LLM-LFM2.5-2.6B-T20

## Resumen

LLM-LFM2.5-2.6B-T20 es una conversión al formato RKNN del modelo LiquidAI/LFM2.5-2.6B, publicada por UGREENDEV. No se trata de un modelo entrenado desde cero, sino de una cuantización empaquetada para ejecutarse sobre la NPU RK1828, con runtime RKNN v1.1.0. El resultado es un artefacto orientado a despliegue en hardware embebido con aceleración NPU, no a inferencia en GPU convencional.

El modelo conserva la arquitectura y los pesos del LFM2.5-2.6B original (2.600 millones de parámetros aproximados, según el nombre), pero los presenta en una configuración concreta: cuantización w4a16 (pesos de 4 bits, activaciones de 16 bits), 8 núcleos NPU y una longitud de contexto declarada de 122.880 tokens (120k) con KVCache en fp16. El repositorio ocupa 2,2 GB e incluye checksums SHA-256 para verificar la integridad de los ficheros.

Su relevancia es acotada pero clara: permite ejecutar un LLM de ~2,6B con contexto muy largo sobre un chip específico (RK1828) en dispositivos con recursos limitados, algo que no se cubre con los formatos habituales (GGUF, safetensors) cuando el objetivo es la NPU. La licencia es "other", heredada del modelo base, y no se han publicado idiomas soportados ni resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (hereda la del modelo base LiquidAI/LFM2.5-2.6B) |
| Parámetros totales | ~2,6B (según el identificador del modelo; no se detalla en la model card) |
| Parámetros activos | No disponible |
| Longitud de contexto | 122.880 tokens (120k) en la configuración publicada |
| Tipos de cuantización | w4a16 (pesos 4 bits, activaciones 16 bits); KVCache en fp16 |
| Idiomas soportados | No disponible |
| Licencia | other (licencia del modelo base en `LICENSE`; se aplican además los términos de RKNN Toolkit y RKNN Runtime) |
| Formato de pesos | RKNN (runtime v1.1.0); el repositorio también está etiquetado como gguf |
| Chips soportados | RK1828 |
| Núcleos NPU | 8 |
| Tamaño del repositorio | 2,2 GB |
| Versión de runtime | RKNN v1.1.0 |
| Revisión de descarga | v1.1.0 |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna ni el proceso de entrenamiento del modelo: la model card de esta conversión se limita a documentar el empaquetado RKNN, los ficheros, la verificación SHA-256 y las condiciones de compatibilidad. Todo lo relativo a arquitectura, datos de entrenamiento, número de tokens vistos, composición del dataset y posibles fases de alineación (RLHF, DPO) corresponde al modelo base LiquidAI/LFM2.5-2.6B y no se detalla aquí.

Lo que sí documenta esta ficha es la innovación de despliegue: una conversión a RKNN con cuantización w4a16 y reparto en 8 núcleos NPU del RK1828, con KVCache en fp16 y una ventana de contexto de 120k tokens. Esa combinación busca reducir la huella de memoria de los pesos (4 bits) manteniendo precisión en activaciones y caché, y aprovechar la NPU del chip para la inferencia. El repositorio incluye un manifiesto `config.json` y un fichero `SHA256SUMS` para validar la integridad de los artefactos antes del despliegue.

## Capacidades

- Generación de texto conversacional: el repositorio está etiquetado como `conversational` y con pipeline `text-generation`.
- Contexto largo: la configuración publicada declara 122.880 tokens de ventana, adecuada para documentos extensos o conversaciones multi-turno largas.
- Ejecución en NPU: pensada para el chip RK1828 con runtime RKNN v1.1.0 y 8 núcleos NPU.
- Compatibilidad con endpoints: el repositorio incluye la etiqueta `endpoints_compatible`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (no se listan idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional en dispositivo embebido: el modelo puede atender diálogos multi-turno en hardware con RK1828, aprovechando la ventana de 120k tokens para mantener historial extenso sin truncar el contexto.
- Procesamiento de documentos largos en el borde: con 122.880 tokens de contexto, es adecuado para resumir o extraer información de informes, contratos o manuales técnicos directamente en el dispositivo, sin enviar datos a la nube.
- Automatización de atención al cliente en equipos locales: integrado en un dispositivo con RK1828, permite gestionar conversaciones con contexto acumulado y reducir la dependencia de servicios externos.
- Generación de texto en aplicaciones de electrónica de consumo: el formato RKNN y la cuantización w4a16 facilitan integrar generación de texto en productos con NPU, con un repositorio de 2,2 GB y verificación de integridad mediante SHA-256.
- Prototipado de pipelines de inferencia en NPU: sirve como referencia para validar el runtime RKNN v1.1.0, la configuración de 8 núcleos y el KVCache en fp16 antes de pasar a producción.
- Despliegue offline con requisitos de privacidad: al ejecutarse localmente sobre el chip, el modelo permite escenarios donde los datos no pueden salir del dispositivo, como documentación interna o registros de soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Chip obligatorio: RK1828, con 8 núcleos NPU y runtime RKNN v1.1.0. No se indica compatibilidad con otras plataformas.
- VRAM estimada: no disponible. El repositorio ocupa 2,2 GB y la cuantización es w4a16, pero no se detalla el consumo exacto de memoria en ejecución.
- GPU recomendadas: no aplica; el artefacto está orientado a NPU RK1828, no a GPU convencionales (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no disponible; el formato RKNN no está pensado para ese escenario.
- Opciones de despliegue: runtime RKNN v1.1.0 con el driver correspondiente. Antes de ejecutar, comprobar la versión del dispositivo con `rknn-smi -v`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Verificación previa: ejecutar `sha256sum -c SHA256SUMS` en el directorio de configuración y desplegar solo si todas las entradas devuelven `OK`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLM-LFM2.5-2.6B-T20 (esta ficha) | ~2,6B | 122.880 tokens | RKNN (w4a16) | other | Hugging Face, revisión v1.1.0 |
| LiquidAI/LFM2.5-2.6B (modelo base) | ~2,6B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Alternativas de ~2-3B en GGUF | No disponible | No disponible | GGUF | Variable | No disponible |

La comparación directa con otras alternativas de la misma categoría no está disponible en la información proporcionada. El único punto de referencia documentado es el modelo base LiquidAI/LFM2.5-2.6B, del que esta publicación es una cuantización para RK1828.

## Limitaciones y advertencias

- Dependencia de hardware: solo funciona en RK1828 con RKNN Runtime v1.1.0 y el driver correspondiente. Usar una versión distinta puede provocar fallos; conviene comprobar la versión con `rknn-smi -v`.
- Coherencia de ficheros: deben usarse conjuntamente los ficheros del directorio de configuración seleccionado (`LFM2.5-2.6B-w4a16-8-122880`), sin mezclar versiones.
- Licencia restrictiva: la licencia es "other" y remite al `LICENSE` del modelo base; además se aplican los términos de RKNN Toolkit y RKNN Runtime. Es necesario revisarlos antes de cualquier uso comercial.
- Idiomas no declarados: no se especifican los idiomas soportados, por lo que no se puede garantizar calidad multilingüe.
- Sesgos y alucinaciones: no hay información publicada sobre sesgos ni tasas de alucinación en esta conversión; deben evaluarse empíricamente antes de usar en producción.
- Ausencia de benchmarks: no hay métricas publicadas que permitan comparar el rendimiento de esta cuantización w4a16 frente al modelo base en tareas estándar.
- Contexto declarado sin validación pública: los 122.880 tokens son la cifra de la configuración, pero no se aportan mediciones de calidad en contextos largos.
- Integridad: es imprescindible verificar los checksums SHA-256 antes del despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/UGREENDEV/LLM-LFM2.5-2.6B-T20
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Documentación de la configuración (inglés): `LFM2.5-2.6B-w4a16-8-122880/README.md`
- Documentación de la configuración (chino): `LFM2.5-2.6B-w4a16-8-122880/README_CN.md`
- Configuración y manifiesto de ficheros: `LFM2.5-2.6B-w4a16-8-122880/config.json`
- Checksums: `LFM2.5-2.6B-w4a16-8-122880/SHA256SUMS`
- Licencia del modelo base: `LICENSE` en la raíz del repositorio
