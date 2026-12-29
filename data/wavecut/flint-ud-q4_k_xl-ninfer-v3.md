# WaveCut/Flint-UD-Q4_K_XL-NInfer-v3

## Resumen

Flint-UD-Q4_K_XL-NInfer-v3 es un artefacto de inferencia en formato `.ninfer` (v3) generado por WaveCut a partir de la cuantización UD-Q4_K_XL del modelo Flint de Recursive, un modelo de mezcla de expertos (MoE) de 39,8B parámetros totales con unos 2,5B parámetros activos por token, orientado a agentes de programación con capacidades de razonamiento y tool calling. El artefacto no re-cuantiza los bloques ggml originales: conserva los bloques del GGUF byte a byte y el motor NInfer multiplica los bloques in situ.

El modelo resuelve la ejecución local y de alto rendimiento de Flint (reasoning, coding, tool calling, salida estructurada) limitando estrictamente el entorno de ejecución a NInfer-all, el fork de NInfer mantenido por el autor (`iamwavecut/ninfer-all`). Las compilaciones estándar de NInfer rechazan el archivo: la familia Flint y los formatos `gguf_*` solo existen en esa línea. El artefacto ocupa 25.109.604.096 bytes (23,4 GiB) y se distribuye con licencia Apache 2.0.

Es relevante por su enfoque de "sin re-cuantización": se mantiene la representación cuantizada heterogénea elegida por Unsloth (Q8_0, Q5_K, Q4_K, IQ4_XS, IQ3_S, Q6_K) y se añade un motor con reutilización de prefijos, canal de razonamiento separado, salida estructurada, decodificación especulativa por búsqueda en contexto y expertos enrutados en GPU, memoria hospedada fijada o lectura directa desde archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) Transformer; 49 bloques: 35 de ventana deslizante (513 posiciones, RoPE) y 14 de atención completa (sin codificación posicional) |
| Parametros totales | 39,8B |
| Parametros activos | ~2,5B por token |
| Longitud de contexto | No disponible (ventana deslizante de 513 posiciones en 35 bloques; longitud máxima total no especificada) |
| Tipos de cuantizacion | Representación GGUF heterogénea sin re-cuantizar: 293 objetos FP32, 159 Q8_0, 85 Q5_K, 43 IQ4_XS, 3 Q4_K, 1 Q6_K, 1 IQ3_S |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (artefacto derivado de GGUF UD-Q4_K_XL) |

Detalles adicionales del artefacto: 47 bloques MoE con 256 expertos enrutados (6 por token, puntuaciones sigmoid renormalizadas), 2 bloques densos iniciales con MLP SwiGLU (6144) y un experto compartido (1024) por bloque MoE. Tabla de tokens y cabeza no enlazada (150.144 tokens) en Q8_0; filas del router, normas, QK-norm por cabeza y attention sinks en FP32. SHA-256 del archivo: `601165e76d16a6e9abe46a0cbec007215b47936cc8085a463a872d9fc37d8d97`.

## Arquitectura y entrenamiento

El modelo es un MoE con 49 bloques: 35 usan atención con ventana deslizante de 513 posiciones con RoPE y 14 emplean atención completa sin codificación posicional. Los dos primeros bloques contienen un MLP SwiGLU denso de 6144; los otros 47 son bloques MoE con 256 expertos enrutados y 6 expertos activos por token, con renormalización de puntuaciones sigmoid, más un experto compartido de 1024. La cuantización procede de Unsloth (`flint-UD-Q4_K_XL.gguf`, revisión `20468edf`), con bancos gate/up en IQ4_XS, Q5_K, Q4_K o IQ3_S y bancos down en Q5_K, IQ4_XS, Q6_K u Q8_0, elegidos bloque a bloque por el GGUF original.

La conversión se realizó con la receta `flint_gguf` de NInfer (revisión `25fda583`), usando los archivos de configuración, tokenizer y plantilla de chat de `RecursiveSI/flint` en la revisión `2a247be0`. El proceso tarda unos 35 segundos en un contenedor de 64 CPU y produce 589 objetos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre el uso de RLHF o DPO. Como innovación operativa, el motor NInfer ofrece decodificación especulativa por búsqueda en contexto, reutilización de prefijos de prompt, canal dedicado parta el razonamiento del modelo y conversión de llamadas a herramientas formato GLM-4.7 a llamadas OpenAI.

## Capacidades

- Generación de texto con canal de razonamiento separado (etiquetas think gestionadas por el motor).
- Programación y generación de código, con orientación explícita a agentes de codificación.
- Tool calling / function calling: las llamadas en formato GLM-4.7 se devuelven como llamadas a herramientas de estilo OpenAI.
- Soporte de agentes y razonamiento multi-paso.
- Salida estructurada y decisiones tipadas ("typed decisions").
- Decodificación especulativa por búsqueda en contexto.
- Concurrencia de 1 a 64 peticiones simultáneas con reutilización de prefijos.
- Capacidades multilingües: no disponible.
- Visión y audio: no disponibles.

## Casos de uso

- Agentes de programación autónomos: el modelo encadena razonamiento, ediciones de código y llamadas a herramientas dentro de un bucle agéntico, aprovechando el canal de razonamiento y la salida de tool calls en formato OpenAI.
- Integración en IDE o CLI de edición de código: con ~2,5B parámetros activos por token, ofrece un coste por token contenido frente a modelos densos de tamaño equivalente, y la decodificación especulativa acelera la generación repetitiva de código.
- Asistentes de revisión de pull requests: la salida estructurada y las decisiones tipadas permiten emitir veredictos clasificados (aprobar, cambios, comentar) además de comentarios textuales.
- Servicios de API concurrentes: el motor admite hasta 64 peticiones simultáneas con reutilización de prefijos, útil para atender múltiples sesiones que comparten un prompt de sistema grande.
- Automatización de operaciones con herramientas externas: las llamadas a funciones permiten enlazar el modelo a shells de CI/CD, APIs de despliegue o sistemas de tickets para ejecutar flujos multi-paso.
- Investigación sobre cuantización e inferencia MoE: el artefacto permite comparar la calidad de la representación heterogénea de Unsloth (Q8_0/Q5_K/Q4_K/IQ4_XS) ejecutada sin re-cuantizar frente a otras rutas de inferencia.
- Despliegue local en estación de trabajo: con 23,4 GiB de archivo y la opción de mantener expertos enrutados en memoria hospedada fijada, encaja en configuraciones con GPU de 24 GB VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Capacidad del archivo: 25.109.604.096 bytes (23,4 GiB). El requisito de VRAM depende de cuántos expertos enrutados se residencian en GPU: el motor permite mantenerlos en GPU, en memoria hospedada fijada (pinned host memory) o leerlos directamente del archivo `.ninfer`.
- GPU recomendadas: no disponibles en la documentación. La imagen Docker del motor se publica como `ghcr.io/iamwavecut/ninfer-all:cuda13.4` y `cuda12.9` para Pascal y Volta.
- Encaje en GPU de consumidor: un archivo de 23,4 GiB no cabe completo en tarjetas de 16 GB; requires 24 GB o más si se mantienen todos los pesos en VRAM, o memoria hospedada fijada en caso contrario.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de `iamwavecut/ninfer-all`), desde sus releases de GitHub o mediante la imagen Docker indicada. Las compilaciones estándar de NInfer rechazan este archivo.
- Compilaciones mínimas: soporte de la familia Flint desde el commit `25fda583`; compilaciones anteriores a `e1f2d961` degeneran algunas prompts en salida basura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Flint (Recursive, pesos base) | 39,8B | ~2,5B | No disponible | Apache 2.0 | Hugging Face (`RecursiveSI/flint`) | Pesos en formato original, revisión `2a247be0` |
| flint-GGUF (Unsloth) | 39,8B | ~2,5B | No disponible | Apache 2.0 | Hugging Face (`unsloth/flint-GGUF`) | Cuantizaciones GGUF, incluida UD-Q4_K_XL (revisión `20468edf`) |
| Flint-UD-Q4_K_XL-NInfer-v3 | 39,8B | ~2,5B | No disponible | Apache 2.0 | Hugging Face (`WaveCut/...`) | Encapsulado `.ninfer` v3; requiere NInfer-all |

No se dispone de información sobre modelos alternativos de otro proveedor con los que comparar parámetros y rendimiento.

## Limitaciones y advertencias

- Dependencia exclusiva del motor: el archivo solo se ejecuta con NInfer-all; las compilaciones estándar de NInfer lo rechazan. Esto limita el ecosistema de despliegue (vLLM, llama.cpp, Ollama y TGI no aparecen como opciones soportadas).
- Versión mínima del motor: compilaciones anteriores a `e1f2d961` pueden decodificar algunos prompts con salida basura.
- Licencia Apache 2.0 en el artefacto derivado; conviene verificar las condiciones de los pesos base y de la cuantización intermedia antes de un uso comercial regulado.
- Riesgo de alucinación: no se ha evaluado en la documentación; el formato de tool calling reemitido puede requerir validación adicional de esquemas en producción.
- Idiomas soportados y contexto máximo total no declarados: la evaluación multilingüe y los casos de contexto muy largo más allá de las ventanas de 513 posiciones de 35 bloques no están documentados.
- Sesgos: no disponibles.
- Peso de artefacto elevado (23,4 GiB) y requisitos de VRAM o memoria hospedada que condicionan el hardware de despliegue.
- El autor solicita financiación para mantener las GPU de desarrollo y pruebas; el soporte continuado del motor no está garantizado por un proyecto institucional.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Flint-UD-Q4_K_XL-NInfer-v3
- Modelo base Flint: https://huggingface.co/RecursiveSI/flint
- Cuantización GGUF de Unsloth: https://huggingface.co/unsloth/flint-GGUF
- NInfer (proyecto upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork del autor): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Contacto del autor: https://selit.ski/#contact
