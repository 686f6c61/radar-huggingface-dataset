# orcarouter/Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-GGUF es una cuantización en formato GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario orcarouter. Se trata de una variante "abliterated", es decir, con las direcciones de rechazo eliminadas del espacio de activaciones para reducir los comportamientos de negativa del modelo alineado original. El resultado es un modelo sin censura orientado a generación de texto, razonamiento, código y flujos agénticos, distribuido exclusivamente en GGUF para su uso con llama.cpp y entornos locales.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 56.376.690.560 parámetros totales (aproximadamente 56,4 mil millones, pese al "35B" del nombre comercial) y, según la nomenclatura "A3B", del orden de 3 mil millones de parámetros activos por token. Está diseñado para cargas de razonamiento y código con capacidad agéntica y soporta inglés y chino. La licencia declarada es Apache 2.0, aunque el acceso al repositorio está restringido y requiere aceptar condiciones en Hugging Face.

Su relevancia actual radica en que permite ejecutar localmente un MoE grande con activación dispersa, lo que reduce el coste de cómputo por token frente a un modelo denso del mismo tamaño, y en que la variante abliterated interesa a quienes necesitan un modelo sin las restricciones de rechazo del alineamiento original para investigación o aplicaciones con requisitos específicos de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun nomenclatura A3B del modelo base |
| Parametros totales | 56.376.690.560 (aproximadamente 56,4 mil millones) |
| Parametros activos | Aproximadamente 3 mil millones por token (inferido de la nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones derivadas del modelo base; niveles concretos no disponibles) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos, en la que solo una fracción de los parámetros totales se activa por token. Con 56,4 mil millones de parámetros totales y alrededor de 3 mil millones activos, el coste computacional por token se aproxima al de un modelo denso de 3B, mientras que la capacidad representacional se acerca a la de un modelo mucho mayor. Esta dispersión es la que hace viable su despliegue local en formato GGUF.

La variante abliterated se obtiene aplicando técnicas de ablación direccional sobre las activaciones del modelo alineado, eliminando las direcciones que producen rechazos. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, el proceso de RLHF/DPO del modelo base ni las innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). El repositorio incluye la etiqueta imatrix, lo que sugiere que algunas cuantizaciones se generaron con matrices de importancia para mejorar la fidelidad de la cuantización.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento y resolución de problemas, con etiquetas think asociadas al modo de razonamiento del modelo base.
- Generación y comprensión de código, orientada a tareas de programación y depuración.
- Capacidades agénticas: ejecución de flujos multi-paso y razonamiento encadenado.
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que facilita su integración en servicios compatibles con la API de OpenAI.
- Ejecución local mediante llama.cpp, sin dependencia de servicios en la nube.
- Comportamiento sin censura (uncensored) gracias a la ablación de las direcciones de rechazo.
- No se ha confirmado soporte de tool calling, visión ni audio en la información disponible.

## Casos de uso

- Asistente de código local: el modelo puede integrarse en un IDE o CLI para autocompletar, explicar y refactorizar código, ejecutándose en GGUF con llama.cpp sin enviar datos a terceros, lo que resulta adecuado para entornos con requisitos de privacidad.
- Agentes autónomos de investigación: su capacidad agéntica y de razonamiento multi-paso permite encadenar búsquedas, lecturas y síntesis en pipelines locales, con la ventaja de que el MoE activa solo unos 3B de parámetros por token y reduce el coste de cómputo.
- Generación de contenido sin restricciones de rechazo: útil en investigación sobre alineamiento, red teaming y estudios de seguridad, donde se necesita un modelo que no decline peticiones por defecto.
- Atención al cliente en inglés y chino: puede gestionar conversaciones multi-turno en ambos idiomas, aunque la longitud de contexto no está confirmada y debe validarse antes de producción.
- Procesamiento de documentación técnica bilingüe: traducción y resumen de material en inglés y chino con un modelo ejecutado en hardware local.
- Experimentación académica con MoE: permite estudiar el comportamiento de un modelo de 56B con activación dispersa en GPUs de consumo mediante cuantización GGUF, sin necesidad de infraestructura de centro de datos.
- Despliegue en entornos air-gapped: al ser un GGUF local con licencia Apache 2.0, puede ejecutarse en sistemas sin conexión a internet, adecuado para sectores regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: un GGUF de un modelo de 56,4B totales ocupa entre aproximadamente 20 GB (cuantización de 3 bits) y 40 GB o más (8 bits), dependiendo del nivel de cuantización; el tamaño del repo es de 64 GB, lo que sugiere que incluye varias cuantizaciones.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o varias RTX 4090 en paralelo para cuantizaciones altas; una única RTX 4090 (24 GB) solo es viable con cuantizaciones muy agresivas y posible offload a RAM.
- GPU de consumo: posible en RTX 3090/4090 con cuantizaciones de 3-4 bits y offload parcial a memoria del sistema, a costa de latencia.
- Despliegue: llama.cpp y derivados (Ollama, LM Studio) son las opciones naturales por el formato GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput: no disponibles; al ser un MoE con aproximadamente 3B activos, el throughput por token debería ser superior al de un denso de 56B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-GGUF | 56,4B | aprox. 3B | no disponible | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (base) | 56,4B | aprox. 3B | no disponible | Apache 2.0 | safetensors |
| Alternativas abliterated de la familia Qwen | no disponible | no disponible | no disponible | variable | GGUF/safetensors |

No se dispone de datos de rendimiento comparado con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- La ablación de rechazos puede degradar capacidades generales del modelo y aumentar la probabilidad de contenido dañino, sesgado o inexacto; no es apta para producción sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la pérdida de alineamiento tras la ablación.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado.
- Longitud de contexto no confirmada; debe validarse empíricamente antes de usarla en tareas de contexto largo.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatización de descargas.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante abliterated conlleva riesgos reputacionales y de cumplimiento que deben evaluarse.
- No hay confirmación de soporte de tool calling, visión o audio; no asumir estas capacidades.
- El repositorio tiene 0 descargas y 7 likes, por lo que su validación por la comunidad es prácticamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
