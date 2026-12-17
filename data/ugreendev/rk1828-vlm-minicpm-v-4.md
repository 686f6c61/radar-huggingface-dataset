# UGREENDEV/RK1828-VLM-MiniCPM-V-4

## Resumen

RK1828-VLM-MiniCPM-V-4 es una conversión a formato RKNN del modelo visión-lenguaje MiniCPM-V-4 de OpenBMB, publicada por UGREENDEV para ejecutarse sobre el chip RK1828 (NPU de Rockchip). El repositorio no contiene pesos en formato estándar de PyTorch ni GGUF utilizable en GPU convencional: distribuye cuatro configuraciones precompiladas de RKNN Toolkit Runtime v1.1.0, cada una con su propio límite de contexto y estrategia de cuantización del KVCache.

El modelo resuelve la inferencia multimodal (image-text-to-text) en dispositivos con aceleración NPU del chip RK1828, con cuantización w4a16 tanto en la torre de visión como en el LLM y 8 núcleos NPU asignados a cada componente. La resolución de entrada de visión está fijada en 448x448. Es relevante para desarrolladores que integran modelos visión-lenguaje en hardware embebido o de borde basado en RK1828, donde no es viable ejecutar el modelo original en FP16.

La licencia declarada es Apache 2.0, heredada del modelo base, aunque el uso está condicionado por los términos de licencia de RKNN Toolkit y RKNN Runtime, que se aplican de forma adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniCPM-V-4; conversión RKNN para NPU) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 16384, 17408, 37376 o 43520 tokens según configuración |
| Tipos de cuantizacion | Vision: w4a16; LLM: w4a16; KVCache: fp16 o int4 según configuración |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (más términos de RKNN Toolkit y RKNN Runtime) |
| Formato de pesos | RKNN (compilado para RK1828); tags gguf y rknn en el repo |
| Resolución de visión | 448x448 |
| Núcleos NPU | 8 (visión) + 8 (LLM) |
| Runtime RKNN | v1.1.0 |
| Chip soportado | RK1828 |
| Tamaño del repositorio | 3.0 GB |

Configuraciones disponibles (todas con Vision 448x448 y cuantización w4a16 en visión y LLM):

| Configuración | Contexto LLM | KVCache |
|---|---|---|
| MiniCPM-V-4-448x448-w4a16-8-16384 | 16384 (16k) | fp16 |
| MiniCPM-V-4-448x448-w4a16-8-17408 | 17408 (17k) | fp16 |
| MiniCPM-V-4-448x448-w4a16-8-37376-kv-int4 | 37376 (36.5k) | int4 |
| MiniCPM-V-4-448x448-w4a16-8-43520-kv-int4 | 43520 (42.5k) | int4 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna ni el proceso de entrenamiento en la documentación proporcionada. El repositorio es una conversión (relación `quantized`) del modelo OpenBMB/MiniCPM-V-4, compilada con RKNN Toolkit para el chip RK1828. La cuantización aplicada es w4a16 (pesos de 4 bits, activaciones de 16 bits) en la torre de visión y en el LLM, con KVCache en fp16 para las configuraciones de 16k y 17k, y en int4 para las de 36.5k y 42.5k. Las cuatro configuraciones emplean 8 núcleos NPU para visión y 8 para el LLM. No hay datos sobre tokens de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones técnicas del modelo base en la información disponible.

## Capacidades

- Inferencia multimodal image-text-to-text: entrada de imagen a 448x448 junto con texto.
- Generación de texto condicionada por imagen (pipeline `image-text-to-text`).
- Conversación multi-turno (tag `conversational` en el repositorio).
- Ventana de contexto configurable entre 16k y 42.5k tokens según la configuración elegida.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni modo thinking en la información disponible.

## Casos de uso

- Descripción de imágenes en dispositivos de borde: el modelo procesa imágenes a 448x448 y genera descripciones en texto sobre el NPU RK1828, adecuado para hardware embebido sin GPU dedicada.
- Asistente visual conversacional en kioscos o paneles: con 16k o 17k tokens de contexto y KVCache fp16, puede mantener conversaciones multi-turno sobre imágenes mostradas por el usuario.
- Análisis de documentos con contexto largo: las configuraciones de 36.5k y 42.5k tokens con KVCache int4 permiten procesar secuencias extensas (por ejemplo, múltiples imágenes o texto largo) en el mismo chip.
- Integración en pipelines de visión por computador en producción: al estar compilado para RKNN Runtime v1.1.0, se despliega directamente en el dispositivo RK1828 con verificación de integridad mediante SHA256SUMS.
- Preguntas y respuestas sobre capturas o fotografías en aplicaciones de campo: la cuantización w4a16 reduce el consumo de memoria, permitiendo ejecución en hardware de bajo consumo.
- Prototipado de aplicaciones VLM en entornos con NPU Rockchip: sirve como referencia de despliegue de MiniCPM-V-4 en RK1828 antes de escalar a otros modelos o configuraciones de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Chip obligatorio: RK1828 (único chip soportado según la model card).
- NPU: 8 núcleos para visión y 8 para el LLM en todas las configuraciones.
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; verificar la versión en dispositivo con `rknn-smi -v`.
- Memoria: no se especifica VRAM/RAM estimada; el repositorio completo ocupa 3.0 GB.
- No es ejecutable en GPU consumer (RTX 4090, etc.) ni en A100/H100: los pesos están compilados en formato RKNN para RK1828.
- Opciones de despliegue: RKNN Runtime v1.1.0 sobre RK1828; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RK1828-VLM-MiniCPM-V-4 (este) | no disponible | 16k–42.5k según config | RK1828 (NPU) | apache-2.0 + términos RKNN | Hugging Face (UGREENDEV) |
| OpenBMB/MiniCPM-V-4 (base) | no disponible | no disponible | GPU convencional | apache-2.0 | Hugging Face (OpenBMB) |
| Otras conversiones RKNN de VLM | no disponible | no disponible | RK1828 | variable | no disponible |

La comparación directa con el modelo base no es posible en términos de rendimiento porque no hay benchmarks publicados en la información disponible; la diferencia principal es el formato (RKNN compilado frente a pesos estándar) y el hardware objetivo (NPU RK1828 frente a GPU).

## Limitaciones y advertencias

- Solo funciona en el chip RK1828; no es portable a GPU ni a otros aceleradores sin reconversión.
- Requiere RKNN Runtime v1.1.0 y driver compatible; una versión distinta puede impedir la ejecución.
- Los ficheros de una configuración deben usarse conjuntamente; mezclar configuraciones no está soportado.
- La resolución de visión está fijada en 448x448, lo que limita el detalle en imágenes de alta resolución.
- La cuantización w4a16 y el KVCache int4 (en las configuraciones de contexto largo) pueden degradar la precisión frente al modelo base en FP16.
- No se documentan idiomas soportados ni sesgos conocidos.
- La licencia Apache 2.0 se complementa con los términos de RKNN Toolkit y RKNN Runtime, que deben revisarse antes de uso comercial.
- Riesgo de alucinación no evaluado en la información disponible; no hay benchmarks que lo cuantifiquen.
- El repositorio tiene pocas descargas (198) y 0 likes, sin evidencia de validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/RK1828-VLM-MiniCPM-V-4
- Modelo base: https://huggingface.co/OpenBMB/MiniCPM-V-4
- Documentación de configuraciones: subdirectorios `MiniCPM-V-4-448x448-w4a16-8-16384/`, `MiniCPM-V-4-448x448-w4a16-8-17408/`, `MiniCPM-V-4-448x448-w4a16-8-37376-kv-int4/` y `MiniCPM-V-4-448x448-w4a16-8-43520-kv-int4/` dentro del repositorio (README.md y README_CN.md).
- No se encontraron papers, blogs, repositorios adicionales ni demos en la información disponible.
