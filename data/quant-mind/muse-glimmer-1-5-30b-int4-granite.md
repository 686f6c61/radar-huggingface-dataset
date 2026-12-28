# quant-mind/Muse-Glimmer-1.5-30B-INT4-granite

## Resumen

Muse-Glimmer-1.5-30B-INT4-granite es un checkpoint cuantizado a 4 bits del modelo multimodal Muse-Glimmer 1.5 (30B) de Meta, empaquetado en el formato propietario `.granite` del motor de inferencia Granite, desarrollado por quantforge-br. No es un GGUF ni un safetensors: un único archivo contiene los pesos, el tokenizador y el drafter DFlash 2 de Meta, y solo la herramienta `granite serve` puede leerlo. El repositorio pertenece a `quant-mind` y esta orientado a inferencia en dos RTX 3090 en paralelo de tensor.

El problema que resuelve es ofrecer una alternativa lista para producción que evita repetir la cuantización: los códigos, escalas y offsets del checkpoint INT4 original de Meta se copian bit a bit y se reorganizan según el orden que esperan los kernels del motor, divididos en dos particiones para las dos GPU. El contexto máximo declarado en el ejemplo de despliegue es de 1.048.576 tokens, con decodificación especulativa de 16 tokens mediante el drafter DFlash 2.

Su relevancia radica en tres puntos: el pipeline es `image-text-to-text` con proyecto de visión dinámico, la licencia es Apache 2.0, y la fidelidad frente al modelo BF16 está medida con divergencia KL (media 0,073 nats y 91,6 % de coincidencia en el token top). Sin embargo, es un artefacto de nicho: depende del motor Granite, no de vLLM ni llama.cpp, y no tiene descargas ni *likes* en el momento de publicarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal de 30B; detalles de arquitectura no declarados en la model card) |
| Parametros totales | 30B (indicado en el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (`--max-context 1048576` en el ejemplo de servicio) |
| Tipos de cuantizacion | INT4 (4 bits, checkpoints originales de Meta en formato INT4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.granite` (archivo propietario; no es GGUF ni safetensors) |
| Tamano del repositorio | 16,2 GB |
| Pipeline | image-text-to-text |
| Modelo base | `meta-models/Muse-Glimmer-1.5-30B-INT4` (revision `a40eef96`) |
| Drafter incluido | `meta-models/Muse-Glimmer-1.5-30B-INT4-assistant` (revision `1966a87a`) |
| Libreria | granite |
| Etiquetas | granite, quantized, region:us |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base (ni si es transformer denso, MoE híbrido u otra variante), ni datos de entrenamiento, ni metodología de cuantización. Lo que sí se documenta explícitamente es que los pesos INT4 no se han vuelto a cuantizar: los códigos de 4 bits, las escalas y los offsets del checkpoint `Muse-Glimmer-1.5-30B-INT4` de Meta se reordenan bit a bit al formato que leen los kernels del motor Granite y se reparten en dos particiones para dos GPU. El autor indica que Meta entrenó estos pesos específicamente para 4 bits, por lo que la divergencia respecto al BF16 mide una distancia real al modelo original y no solo una pérdida de cuantización.

La innovación técnica destacable en el empaquetado es la integración de la decodificación especulativa: el archivo `.granite` incluye el drafter DFlash 2 de Meta, y el arranque se hace con `--spec 16`, es decir, con 16 tokens candidatos por paso de verificación. Para entrada de imagen se requiere el proyecto `mmproj-Muse-Glimmer-1.5-30B-INT4.gguf` del repositorio `meta-models/Muse-Glimmer-1.5-30B-GGUF`, activado con `--vision dynamic`. No consta información sobre RLHF, DPO, número de tokens de entrenamiento ni composición del conjunto de datos.

## Capacidades

- Generación de texto y razonamiento de forma general, según el pipeline multimodal declarado.
- Entrada de imagen y texto (`image-text-to-text`) mediante el proyecto del repositorio GGUF de Meta, con gestión dinámica de la resolución.
- Decodificación especulativa con el drafter DFlash 2 incluido en el propio archivo de pesos (16 tokens candidatos).
- Ventana de contexto de hasta 1.048.576 tokens para entradas de texto largas o múltiples imágenes con texto extenso.
- Soporte del motor Granite para reparto en paralelo de tensor sobre dos tarjetas (`--gpu 0,1`).
- Inglés y portugués aparecen en la evaluación de fidelidad de la cuantización, aunque no se declara oficialmente la lista de idiomas soportados.
- Capacidades de *tool calling*, agentes, matemáticas o audio: no disponible en la información publicada; no obstante, la tabla de calidad incluye una categoría "Agent", lo que sugiere evaluación en ese tipo de cargas.
- Modo de razonamiento (*thinking*): no disponible.

## Casos de uso

- **Análisis de documentos e imágenes combinados**: el modelo acepta imagen y texto y dispone de una ventana de 1.048.576 tokens, lo que permite pasar lotes grandes de páginas escaneadas junto con su transcripción y formular preguntas sobre el conjunto en una sola llamada.
- **Atención al cliente sobre historial largo**: el contexto de un millón de tokens permite mantener conversaciones de muchas sesiones y adjuntar capturas de pantalla del usuario usando el proyecto de visión con resolución dinámica.
- **Procesamiento de código con ventana completa**: la fidelidad de la cuantización frente al BF16 es especialmente buena en Go (KL 0,053 y 94,2 % de coincidencia en el token top) y Python (KL 0,125), por lo que es una opción razonable para asistencia de código en un repositorio completo.
- **Flujos agénticos**: con `--spec 16` y el drafter integrado, el motor reduce el coste de las generaciones largas típicas de un bucle de llamadas a herramientas; el paquete no tiene limitación de licencia para uso comercial (Apache 2.0).
- **Despliegue con hardware de gama alta limitado**: al repartir el modelo entre dos RTX 3090 y ocupar 16,2 GB en el repositorio, es una alternativa para equipos que no tienen una H100 pero sí dos tarjetas de 24 GB, con `granite serve` como servidor.
- **Evaluación comparativa de cuantizaciones**: sirve como referencia de rendimiento INT4 frente al modelo BF16 publicado por Meta, usando la tabla de KL y coincidencia en el token top como métricas de seguimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta una evaluación de calidad de la cuantización frente a la versión BF16 sobre 59.911 filas de cinco dominios, con divergencia KL en nats e intervalos de confianza del 95 % por ventanas completas:

| Texto | Divergencia KL | Coincidencia en token top |
|---|---:|---:|
| Inglés | 0,072 [0,059; 0,089] | 90,8 % |
| Portugués | 0,070 [0,062; 0,077] | 89,9 % |
| Go | 0,053 [0,040; 0,067] | 94,2 % |
| Python | 0,125 [0,109; 0,142] | 90,5 % |
| Agent | 0,047 [0,037; 0,058] | 92,6 % |
| Media | 0,073 [0,068; 0,079] | 91,6 % |

## Requisitos de hardware

- **VRAM estimada**: el repositorio ocupa 16,2 GB, por lo que el reparto en dos GPU se ajusta a dos tarjetas de 24 GB con margen para KV cache y el proyecto de visión.
- **GPU recomendadas por el autor**: dos RTX 3090 en paralelo de tensor (`--gpu 0,1`); es el único perfil oficial documentado.
- **Consumer GPU**: dos RTX 3090, con soporte específico en el motor para este reparto en dos tarjetas; otros perfiles no están documentados.
- **Contexto**: el ejemplo de despliegue fija `--max-context 1048576`, lo que implica un KV cache muy grande; habrá que ajustar a la baja según la memoria libre real.
- **Formatos de despliegue**: exclusivamente el motor Granite (`granite serve`); el archivo `.granite` no lo leen vLLM, TGI, llama.cpp, Ollama ni ninguna otra herramienta, según la propia model card.
- **Visión**: requiere descargar aparte `mmproj-Muse-Glimmer-1.5-30B-INT4.gguf` del repositorio `meta-models/Muse-Glimmer-1.5-30B-GGUF` y activar `--vision dynamic`.
- **Latencia y throughput**: no disponible; no se publican mediciones de tokens por segundo ni de tiempo hasta el primer token, aunque la decodificación especulativa con `--spec 16` está habilitada por defecto en el ejemplo.
- **Comando de arranque de referencia**: `granite serve Muse-Glimmer-1.5-30B-INT4.granite --gpu 0,1 --max-context 1048576 --spec 16 --mmproj mmproj-Muse-Glimmer-1.5-30B-INT4.gguf --vision dynamic`.

## Comparativa con modelos similares

La model card no ofrece comparativas con otros modelos de la misma categoría, y el formato propietario `.granite` limita la comparación directa. Los únicos puntos de referencia documentados son el propio checkpoint de origen y la versión BF16 de Meta:

| Modelo | Parámetros | Contexto | Formato | Licencia | Rendimiento frente al original |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4-granite (este) | 30B | 1.048.576 (ejemplo) | `.granite` | Apache 2.0 | KL media 0,073 nats; 91,6 % token top igual (frente a BF16) |
| Muse-Glimmer-1.5-30B-INT4 (`meta-models`) | 30B | no disponible | no disponible | no disponible | Es el checkpoint de origen; misma precisión de códigos 4 bits |
| Muse-Glimmer-1.5-30B-GGUF (`meta-models`) | 30B | no disponible | GGUF (y `mmproj` aparte) | no disponible | no disponible |
| Muse-Glimmer-1.5-30B (BF16) | 30B | no disponible | no disponible | no disponible | Referencia de calidad (0 nats por definición) |

No se dispone de datos de modelos alternativos de terceros (arquitectura, contexto o benchmarks) en la información proporcionada.

## Limitaciones y advertencias

- **Compatibilidad de formato**: el archivo `.granite` solo lo lee el motor Granite; no es portable a vLLM, TGI, llama.cpp, Ollama ni safetensors. La portabilidad es nula fuera de ese stack.
- **Riesgo de alucinación**: no evaluado en la model card; el pipeline es multimodal, con los riesgos habituales de descripción errónea de imágenes y de confusiones entre texto y elementos visuales.
- **Idiomas**: no se declara lista oficial de idiomas; la evaluación de calidad cubre inglés, portugués, Go, Python y una categoría de agentes, pero no garantiza cobertura multilingüe amplia.
- **Arquitectura desconocida**: no se documentan parámetros activos ni detalles del modelo base, lo que dificulta estimar coste por token y planificar escalado.
- **Requisitos de hardware rígidos**: el único perfil documentado son dos RTX 3090; el contexto de 1.048.576 tokens requiere memoria adicional no cuantificada y probablemente no sea alcanzable con 48 GB totales de VRAM.
- **Dependencia externa para visión**: hay que descargar por separado el proyecto `mmproj-Muse-Glimmer-1.5-30B-INT4.gguf` de otro repositorio; la versión del proyecto debe coincidir con el checkpoint.
- **Licencia de uso comercial**: Apache 2.0 en este repositorio, pero no se specify la licencia del modelo base de Meta, que puede imponer condiciones adicionales al uso derivado.
- **Madurez**: 0 descargas y 0 *likes* en el momento de la publicación; repositorio creado y actualizado el 2026-12-28, sin evidencia de uso en producción.
- **Formato propietario del drafter**: la decodificación especulativa depende del drafter DFlash 2 de Meta empaquetado con los pesos; cualquier actualización del motor Granite debe garantizar compatibilidad bit a bit con esas revisiones concretas (`a40eef96` y `1966a87a`).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/quant-mind/Muse-Glimmer-1.5-30B-INT4-granite
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Drafter DFlash 2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Repositorio GGUF con el proyecto de visión: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Motor Granite: https://github.com/quantforge-br/granite
