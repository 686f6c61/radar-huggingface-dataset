# saulrichardson/agentic-browser-qwen4-35b-a3b-gguf

## Resumen

Agentic Browser compact Qwen4-35B-A3B es un paquete de pesos GGUF de precisión mixta derivado del modelo multimodal Qwen4-35B-A3B de Qwen. Lo publica el desarrollador saulrichardson como artefacto de desarrollo del proyecto Agentic Browser, un navegador autónomo que ejecuta una VM de Chromium local, ensaya acciones sobre una copia aislada y revisa los resultados antes de replicarlos. No es un modelo entrenado desde cero, sino una cuantización modificada pensada para servir localmente en ese entorno.

El paquete se distribuye en tres ficheros: el modelo principal en precisión mixta (17,92 GiB), una tabla de embeddings por capa en IQ4_NL (10,73 GiB) y un proyector de visión Q8 (0,57 GiB). La arquitectura de origen es un transformer con mezcla de expertos (MoE), según se deduce del sufijo A3B del nombre base, aunque la model card no detalla la configuración exacta de expertos ni la longitud de contexto nativa.

Su relevancia es acotada: se trata de un artefacto de un proyecto concreto, con cero descargas y cero likes en el momento de la consulta, y requiere un motor llama.cpp parcheado que solo se distribuye con el setup de Agentic Browser. Es útil para quien quiera reproducir ese entorno, no como modelo generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según el modelo base Qwen4-35B-A3B; configuración detallada no disponible |
| Parámetros totales | 20.480.458.752 (dato de safetensors del repo); el nombre del modelo base indica 35B, discrepancia no aclarada en la información disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible como valor nativo; la configuración de servicio probada usa una ranura de 32K |
| Tipos de cuantización | Precisión mixta en el modelo principal (expertos seleccionados con precisión adicional), IQ4_NL para los embeddings por capa, Q8_0 para el proyector de visión |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tres ficheros: modelo, embeddings PLE y proyector multimodal) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos y capacidad multimodal de entrada imagen-texto, según la etiqueta de pipeline image-text-to-text. Esta publicación no entrena nada: aplica una cuantización de precisión mixta sobre los pesos originales, conservando mayor precisión en expertos seleccionados, y separa la tabla de embeddings por capa en un GGUF IQ4_NL independiente que el runtime carga por la ruta PLE. El proyector de visión es el Q8 sin modificar de la conversión de ggml-org fijada en un commit concreto.

No hay información sobre volumen de tokens de entrenamiento, composición del dataset ni etapas de alineación (RLHF o DPO) del modelo base. La innovación técnica de este paquete es de despliegue, no de entrenamiento: la separación de embeddings y la precisión mixta por expertos buscan reducir el peso en disco y memoria manteniendo calidad en las partes sensibles, a costa de exigir un motor parcheado que sepa preparar el prefijo multimodal exacto.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen4-35B-A3B.
- Entrada multimodal imagen-texto mediante el proyector de visión Q8 incluido.
- Ejecución de tareas de navegador dentro del proyecto Agentic Browser: ensayo de acciones sobre copia aislada y revisión previa a la réplica.
- Soporte de tool calling y de razonamiento multi-paso: no confirmado explícitamente en la información disponible, aunque el caso de uso del proyecto lo presupone.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Audio: no disponible.

## Casos de uso

- Automatización de navegación web supervisada: el modelo opera dentro de Agentic Browser ejecutando acciones en una VM de Chromium local, las ensaya sobre una copia aislada y las revisa antes de aplicarlas, lo que encaja con flujos donde un error en producción es costoso.
- Pruebas de regresión de interfaces web: al ensayar acciones sobre una copia aislada, sirve para validar recorridos de usuario antes de tocar el entorno real.
- Extracción de información de páginas con componente visual: el proyector de visión permite interpretar capturas o elementos renderizados junto al texto de la página.
- Agentes locales con requisito de privacidad: al ejecutarse con llama.cpp en local, los datos de navegación no salen de la máquina, adecuado para entornos con datos sensibles.
- Reproducción de investigación en agentes de navegador: el bundle fija versiones y checksums, lo que facilita repetir experimentos de forma determinista.
- Despliegue en estaciones de trabajo sin GPU de datacenter: la configuración probada usa cuatro hilos de CPU, lo que permite servir el modelo en hardware modesto a costa de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Peso en disco del bundle completo: 31,4 GB de repositorio (17,92 GiB de modelo, 10,73 GiB de embeddings, 0,57 GiB de proyector).
- VRAM estimada: no disponible con cifras del autor; por el tamaño de los ficheros, la carga completa no cabe en GPUs de consumo de 8-12 GB y requiere al menos hardware de 24 GB o más, o bien descarga parcial a memoria del sistema.
- La configuración probada por el autor usa CPU con cuatro hilos, caché KV en F16, batch y microbatch de 1024 y una ranura de 32K, lo que sugiere viabilidad en CPU con latencia alta.
- GPU recomendadas: no disponible en la información proporcionada.
- Motor de despliegue: exclusivamente el llama.cpp parcheado que se distribuye con Agentic Browser; no se garantiza compatibilidad con llama.cpp estándar, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Agentic Browser compact Qwen4-35B-A3B | 20,48B según safetensors; 35B según nombre | 32K en la configuración probada | Apache 2.0 | GGUF con motor parcheado |
| Qwen/Qwen4-35B-A3B (base) | 35B según nombre | no disponible | Apache 2.0 | Pesos originales en Hugging Face |
| ggml-org/Qwen4-35B-A3B-GGUF | 35B según nombre | no disponible | Apache 2.0 | GGUF estándar para llama.cpp |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Requiere un motor llama.cpp parcheado distribuido solo con el setup de Agentic Browser; con llama.cpp estándar el prefijo multimodal puede no prepararse correctamente.
- Los tres ficheros deben usarse juntos: el modelo principal no funciona sin los embeddings PLE ni sin el proyector de visión.
- Discrepancia entre los 35B del nombre del modelo base y los 20,48B declarados en safetensors; conviene verificar antes de dimensionar hardware.
- Sin datos publicados de benchmarks, idiomas ni sesgos; no hay evidencia de calidad fuera del caso de uso del proyecto.
- Riesgo de alucinación inherente al modelo base, no evaluado en esta publicación.
- Cero descargas y cero likes: no hay validación comunitaria del artefacto.
- La licencia Apache 2.0 permite uso comercial, pero el motor parcheado y el proyecto Agentic Browser deben revisarse por separado.
- El checksum del bundle fija versiones concretas; actualizar cualquiera de los ficheros rompe la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saulrichardson/agentic-browser-qwen4-35b-a3b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conversión GGUF de referencia: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF/tree/06c1bf24df22f0045948928730f4ac8169a81f30
- Repositorio Agentic Browser: https://github.com/saulrichardson/agentic-browser
- Guía de instalación: https://github.com/saulrichardson/agentic-browser/blob/main/docs/setup.md
