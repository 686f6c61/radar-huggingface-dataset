# UGREENDEV/LLM-Qwen2.5-7B-Instruct-T20

## Resumen

LLM-Qwen2.5-7B-Instruct-T20 es una conversión y cuantización a formato RKNN del modelo Qwen/Qwen2.5-7B-Instruct, publicada por UGREENDEV. No se trata de un modelo nuevo entrenado desde cero, sino de un derivado optimizado para ejecutarse sobre el acelerador NPU RK1828 de Rockchip, con cuantización w4a16 y 8 núcleos NPU. El repositorio ocupa 5,4 GB e incluye el conjunto de ficheros necesario para desplegar la inferencia en ese hardware concreto.

El interés de esta ficha es acotado: para desarrolladores que trabajan con placas y SoC basados en RK1828, este paquete ofrece un Qwen2.5-7B-Instruct listo para ejecutar en NPU con una ventana de contexto configurada de 5120 tokens y KVCache en fp16. Para el resto de escenarios (GPU, CPU, servidores), no aporta ventajas frente al modelo base original en safetensors o GGUF.

La relevancia actual radica en la creciente demanda de ejecutar LLMs de 7B en dispositivos de borde con NPU dedicada, donde la cuantización w4a16 y el runtime RKNN v1.1.0 permiten reducir el consumo y la memoria frente a alternativas en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B-Instruct) |
| Parametros totales | 7B (modelo base Qwen2.5-7B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 5120 tokens (configuracion w4a16-8-5120) |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits); KVCache en fp16 |
| Idiomas soportados | No disponible en la model card |
| Licencia | Apache 2.0 (modelo base); se aplican tambien los terminos de RKNN Toolkit y RKNN Runtime |
| Formato de pesos | RKNN (no safetensors ni GGUF estandar) |
| Runtime | RKNN Runtime v1.1.0 |
| Chips soportados | RK1828 |
| Nucleos NPU | 8 |
| Tamano del repositorio | 5,4 GB |
| Revision | v1.1.0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen2.5-7B-Instruct de Alibaba, un transformer decoder-only de 7.000 millones de parámetros con atención estándar y entrenamiento de instrucciones. Esta publicación no incluye información sobre el entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO), ya que el autor solo documenta el proceso de conversión a RKNN.

La innovación técnica de este repositorio es la conversión y cuantización a w4a16 para el NPU RK1828, con 8 núcleos NPU activos y KVCache en fp16. El paquete se distribuye con checksums SHA-256 (fichero `SHA256SUMS`) y requiere el runtime RKNN v1.1.0 y el driver correspondiente, verificable con `rknn-smi -v`. No se documentan técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en modo instruct, heredada de Qwen2.5-7B-Instruct.
- Razonamiento, código y matemáticas según las capacidades del modelo base (no se detallan en la model card).
- Soporte de conversaciones multi-turno dentro de la ventana de 5120 tokens.
- Capacidades multilingües: no disponibles en la documentación proporcionada.
- No se documenta soporte explícito de tool calling, function calling, agentes o modos de razonamiento extendido en esta conversión.
- Ejecución en NPU RK1828 con runtime RKNN v1.1.0.

## Casos de uso

- Inferencia en dispositivos de borde con RK1828: el paquete está pensado para ejecutar Qwen2.5-7B-Instruct directamente en la NPU del SoC, reduciendo la dependencia de CPU y GPU externas en equipos embebidos.
- Asistentes locales en hardware empotrado: con 5120 tokens de contexto y KVCache fp16, el modelo puede mantener conversaciones multi-turno en dispositivos con recursos limitados.
- Prototipado de aplicaciones de texto en placas Rockchip: permite validar flujos conversacionales antes de portar a producción, usando el runtime RKNN v1.1.0 y el driver compatible.
- Generación de texto en entornos sin conectividad: al ejecutarse localmente en NPU, es adecuado para escenarios offline donde no se puede depender de APIs en la nube.
- Evaluación de cuantización w4a16 en NPU: útil para medir la degradación de calidad frente al modelo base en fp16/bf16 y decidir si la cuantización es aceptable para la aplicación.
- Integración en pipelines de dispositivos UGREEN con RK1828: el repositorio incluye checksums y estructura de configuración que facilitan el despliegue reproducible en ese ecosistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU RK1828 (8 núcleos NPU), con runtime RKNN v1.1.0 y driver compatible.
- VRAM/RAM estimada: no disponible en la documentación; el repositorio ocupa 5,4 GB en disco.
- GPU recomendadas: no aplica; el formato RKNN está orientado a la NPU RK1828, no a GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible; el paquete no está pensado para RTX 4090, A100, H100 ni similares.
- Opciones de despliegue: runtime RKNN v1.1.0 sobre RK1828; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Verificación previa: ejecutar `rknn-smi -v` en el dispositivo para confirmar la versión del runtime antes de desplegar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UGREENDEV/LLM-Qwen2.5-7B-Instruct-T20 | 7B | 5120 tokens | RKNN (w4a16) | Apache 2.0 | Hugging Face, revision v1.1.0 |
| Qwen/Qwen2.5-7B-Instruct | 7B | Hasta 131072 tokens (según model card original) | Safetensors | Apache 2.0 | Hugging Face |
| Versiones GGUF de Qwen2.5-7B-Instruct | 7B | Variable según cuantización | GGUF | Apache 2.0 | Hugging Face (comunidad) |

La diferencia clave frente al modelo base y a las versiones GGUF es el formato RKNN y la orientación exclusiva a NPU RK1828; en contexto y portabilidad, el modelo base original ofrece más flexibilidad.

## Limitaciones y advertencias

- El paquete solo funciona en chips RK1828 con runtime RKNN v1.1.0 y driver compatible; no es portable a GPU ni CPU estándar.
- La ventana de contexto está limitada a 5120 tokens en esta configuración, muy por debajo del contexto máximo del modelo base original.
- La cuantización w4a16 puede introducir degradación de calidad frente al modelo en fp16/bf16; no se publican métricas que cuantifiquen esa pérdida.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas específicas de esta conversión; deben asumirse los del modelo base Qwen2.5-7B-Instruct.
- La licencia Apache 2.0 del modelo base se mantiene, pero se aplican además los términos del RKNN Toolkit y del RKNN Runtime, que deben revisarse antes de uso comercial.
- Es obligatorio usar conjuntamente los ficheros de la configuración seleccionada (`Qwen2.5-7B-Instruct-w4a16-8-5120`) y verificar los checksums SHA-256 antes de desplegar.
- El número de descargas (170) y de likes (0) es bajo, lo que sugiere poca validación comunitaria del paquete.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento extendido en esta conversión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/UGREENDEV/LLM-Qwen2.5-7B-Instruct-T20
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Documentación de configuración (inglés): `Qwen2.5-7B-Instruct-w4a16-8-5120/README.md` dentro del repositorio
- Documentación de configuración (chino): `Qwen2.5-7B-Instruct-w4a16-8-5120/README_CN.md` dentro del repositorio
- Fichero de licencia: `LICENSE` en la raíz del repositorio
- Aviso de atribución y requisitos de uso: `Notice` en la raíz del repositorio
- Checksums: `Qwen2.5-7B-Instruct-w4a16-8-5120/SHA256SUMS`
