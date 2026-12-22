# William-WSDS/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse Glimmer 1.5 30B es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por Meta, publicado en diciembre de 2026 bajo licencia Apache-2.0 con una política de uso adicional (Muse Glimmer Usage Policy). El repositorio analizado, `William-WSDS/Muse-Glimmer-1.5-30B-GGUF`, es una copia byte a byte de dos ficheros GGUF de Meta (los pesos INT4 en Q4_K y el proyector multimodal `mmproj`) realizada por Ward Software Defined Systems LLC para que el sistema operativo embraOS pueda fijarlos por hash sha256 y cargarlos con su llama.cpp integrado.

El modelo tiene 27.854.794.240 parámetros (unos 27,85 mil millones) y una arquitectura propia denominada `muse-glimmer` de 52 capas, con atención híbrida: cada cuarta capa atiende al prompt completo y las otras 39 a una ventana deslizante de 2.048 tokens, sobre una ventana de contexto declarada de 1.048.576 tokens. Incorpora modo de razonamiento siempre activo con niveles de esfuerzo configurables (`low`, `medium`, `high`, `xhigh`) y un borrador (`dflash`) para decodificación especulativa que no se incluye en este repositorio.

Su relevancia radica en que ofrece un modelo multimodal de gran contexto (1M tokens) con pesos entrenados directamente a cuatro bits y almacenados sin pérdida como Q4_K, lo que reduce el requisito de memoria a unos 14,6 GiB para el modelo más 1,6 GiB para el proyector, permitiendo inferencia local en hardware de consumo alto o estaciones de trabajo con GPU de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `muse-glimmer` (transformer híbrido: 52 capas, 13 de atención global y 39 de ventana deslizante de 2.048 tokens) |
| Parametros totales | 27.854.794.240 (~27,85 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens (1M); en embraOS el servidor se configura a 32.768 tokens por defecto |
| Tipos de cuantizacion | INT4 Q4_K (pesos del modelo, entrenados a 4 bits y almacenados sin pérdida como Q4_K); proyector en Q8_0, Q4_1, BF16 y F32; existe además una versión BF16 en otro repositorio del mismo autor |
| Idiomas soportados | no disponible (la model card advierte de que no se ha evaluado en todos los idiomas de sus datos de entrenamiento) |
| Licencia | Apache-2.0, con Muse Glimmer Usage Policy de Meta aplicable |
| Formato de pesos | GGUF (llama.cpp); 731 tensores en el modelo (418 Q4_K, 313 F32) y 810 tensores en el proyector |

## Arquitectura y entrenamiento

La arquitectura `muse-glimmer` es un transformer multimodal con atención híbrida: de las 52 capas, cada cuarta capa (13 en total) atiende a la totalidad del prompt y las 39 restantes operan con una ventana deslizante de 2.048 tokens. Esta combinación permite alcanzar una ventana de contexto de 1.048.576 tokens manteniendo un coste de memoria de caché KV acotado, ya que solo las capas globales conservan todos los tokens. El modelo integra un proyector multimodal de tipo `muse-glimmer-1.5` que convierte imágenes en tokens de entrada, con un límite de 4.096 tokens por imagen según la model card de Meta (embraOS lo restringe a 1.024).

Los pesos fueron entrenados por Meta directamente a cuatro bits y el fichero GGUF los almacena sin pérdida como Q4_K, lo que evita la degradación típica de una cuantización posterior. El modelo siempre ejecuta razonamiento interno, controlado mediante el parámetro `reasoning_effort` con cuatro niveles (`low`, `medium`, `high`, `xhigh`, siendo `xhigh` el valor por defecto). Meta publica además un borrador `dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf` para decodificación especulativa, aunque no está incluido en este repositorio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con razonamiento interno siempre activo y niveles de esfuerzo configurables.
- Comprensión de imágenes (pipeline `image-text-to-text`) mediante el proyector multimodal incluido en el fichero `mmproj`.
- Razonamiento multi-paso, con advertencia explícita de Meta sobre posibles errores en escenarios poco representados en los datos de entrenamiento.
- Contexto muy largo (hasta 1.048.576 tokens), adecuado para documentos extensos o conversaciones prolongadas.
- Capacidades multilingües: no disponibles en los metadatos; Meta indica que no ha evaluado todos los idiomas de entrenamiento.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Entrada de audio: no soportada (indicado explícitamente por Meta).
- Parámetros de muestreo recomendados incluidos en el fichero: temperatura 1.0, top_p 0.95, top_k 64.

## Casos de uso

- Asistente multimodal local en estación de trabajo: con 14,6 GiB de modelo más 1,6 GiB de proyector, el modelo cabe en una GPU de 24 GB y permite consultas sobre imágenes y texto sin salida a la nube, útil en entornos con requisitos de privacidad.
- Análisis de documentos extensos: la ventana de 1M tokens permite procesar libros, expedientes o repositorios completos en una sola pasada, aunque en la práctica el servidor de embraOS se limita a 32.768 tokens por defecto.
- Razonamiento con esfuerzo ajustable: el parámetro `reasoning_effort` permite usar `low` para consultas rápidas y `xhigh` para problemas complejos de matemáticas o lógica, equilibrando latencia y calidad.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo y entrada de imágenes (capturas de pantalla, facturas) procesadas por el proyector multimodal.
- Generación y revisión de código asistida por imagen: el modelo puede leer diagramas de arquitectura o capturas de errores y generar explicaciones o parches, siempre que se integre con guardrails adicionales.
- Evaluación de sistemas de IA en investigación: al ser Apache-2.0 con pesos abiertos y cuantización INT4 nativa, sirve como banco de pruebas para estudiar el impacto de la cuantización y del razonamiento interno en tareas multimodales.
- Despliegue embebido en sistemas operativos: el caso de uso declarado por el repositorio es servir el modelo como modelo nativo de embraOS mediante el llama.cpp integrado (build `b13494`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,6 GiB para el modelo Q4_K con ventana de 32.768 tokens, más 0,4 GiB adicionales por cada 32.768 tokens de ventana (por las 13 capas de atención global), más 1,6 GiB para el proyector multimodal. En total, unos 16,6 GiB en configuración base.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño de memoria, encaja en GPU de 24 GB (RTX 4090, RTX 3090, A10G) y en A100/H100 con holgura.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB con la ventana por defecto; ventanas muy largas (cientos de miles de tokens) requieren GPUs de centro de datos.
- Opciones de despliegue: llama.cpp (build `b13494` o superior; llama.cpp 1.1.1 falla con "unknown projector type: muse-glimmer-1.5"), `llama-server` con `--mmproj` y `--image-max-tokens 1024`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de compatibilidad: el repositorio incluye etiqueta `endpoints_compatible` en los metadatos del Hub.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La única referencia cruzada disponible es la versión BF16 del mismo modelo en otro repositorio del mismo autor (`William-WSDS/Muse-Glimmer-1.5-30B-BF16-GGUF`), que ofrece mayor precisión a cambio de mayor consumo de memoria.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B (este repo, GGUF INT4) | 27,85B | 1.048.576 | Q4_K nativo | Apache-2.0 + Usage Policy | Hugging Face |
| Muse Glimmer 1.5 30B BF16 GGUF | 27,85B | 1.048.576 | BF16 | Apache-2.0 + Usage Policy | Hugging Face (mismo autor) |
| Muse Glimmer 1.5 30B original (meta-models) | 27,85B | 1.048.576 | GGUF INT4 + borrador dflash | Apache-2.0 + Usage Policy | Hugging Face |

## Limitaciones y advertencias

- Meta advierte de que el modelo puede producir respuestas inexactas, sesgadas u objetables.
- Puede cometer errores en razonamiento multi-paso, especialmente en escenarios poco representados en sus datos de entrenamiento.
- No acepta entrada de audio.
- No ha sido evaluado en todos los idiomas de su entrenamiento; el rendimiento puede degradarse fuera de los idiomas que domina.
- La inferencia cuantizada puede diferir ligeramente en calidad respecto a la precisión completa.
- La Muse Glimmer Usage Policy de Meta se aplica además de la licencia Apache-2.0: prohíbe, entre otras cosas, no revelar a los usuarios finales los peligros conocidos del sistema de IA y presentar la salida del modelo como generada por humanos; el modelo no está destinado a menores de 18 años.
- Meta señala que las salvaguardas integradas pueden debilitarse o eliminarse modificando el modelo, y recomienda desplegarlo con protecciones adicionales, como confirmación humana antes de acciones irreversibles.
- Este repositorio no es de Meta: es una copia de Ward Software Defined Systems LLC, sin pruebas, aprobación ni respaldo de Meta.
- El proyector solo es compatible con llama.cpp build `b13494` o superior; versiones anteriores (1.1.1) fallan al cargar la imagen.
- El parámetro `reasoning_effort` solo acepta `low`, `medium`, `high` y `xhigh`; `minimal` y `max` devuelven HTTP 400 y cualquier otro valor provoca HTTP 500 en la plantilla de chat.
- El borrador de decodificación especulativa `dflash` de Meta no está incluido en este repositorio, por lo que no se puede aprovechar esa aceleración.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/William-WSDS/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Versión BF16 del mismo autor: https://huggingface.co/William-WSDS/Muse-Glimmer-1.5-30B-BF16-GGUF
- Licencia: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/blob/main/LICENSE
- Política de uso: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- Proyecto embraOS: https://github.com/Ward-Software-Defined-Systems/embraOS
