# SummonGovernance/Mistral-5-Nano-95B-A7B-abliterated-short-thinking-Basalt

## Resumen

Mistral 5 Nano 95B A7B abliterated short-thinking Basalt es una reedición de pesos (pack) del modelo `mrfakename/NemoChonk-Nano-95B-A7B-Preview-abliterated`, publicada por SummonGovernance el 21 de diciembre de 2026. Se trata de un modelo de mezcla de expertos (MoE) con 95.000 millones de parámetros totales y 7.000 millones activos, orientado a tareas de imagen-texto-a-texto y con una ventana de contexto de 262.144 tokens. La reedición añade dos modificaciones sobre la matriz de salida para reducir de forma drástica la longitud del razonamiento interno.

El resultado medido por el autor es una reducción del 76 % en tokens de pensamiento respecto al modelo sin editar (de 32.696 a 7.800 tokens sobre 12 prompts y 2 semillas), manteniendo 13 de 14 respuestas verificables correctas y eliminando las ejecuciones que agotaban el presupuesto de 6.000 tokens de razonamiento. Además, el modelo está abliterated (pesos modificados para eliminar rechazos) y se distribuye en formato MXFP4 dentro del motor Basalt, con una alternativa GGUF para llama.cpp.

Su relevancia actual radica en que ofrece un modelo MoE grande con capacidades multimodales y de agente a coste de inferencia de un modelo de 7B activos, con un ajuste que ataca uno de los principales cuellos de botella en producción: el exceso de tokens de razonamiento en modelos con modo de pensamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformador; 29 capas con 130 expertos por capa segun la configuracion citada en la model card |
| Parametros totales | 95B (95.000 millones) |
| Parametros activos | 7B (7.000 millones, denotado A7B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | MXFP4 (pack Basalt); MXFP8 en la matriz `output` (262.144 x 3.072, sin termino de sesgo); GGUF disponible en repositorio separado; KV cache en int8 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (enlace: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md) |
| Formato de pesos | MXFP4 en pack Basalt (.basalt) y GGUF para llama.cpp |
| Tamano del repositorio | 59,2 GB |
| Pipeline | image-text-to-text |
| Modelo base | mrfakename/NemoChonk-Nano-95B-A7B-Preview-abliterated |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos derivada de `NemoChonk-Nano-95B-A7B-Preview`, con 95B parámetros totales y 7B activos, 29 capas y expertos distribuidos a razón de 130 por capa en la configuración de referencia del motor Basalt. El pipeline declarado es image-text-to-text, por lo que acepta entradas de imagen y texto. La ventana de contexto es de 262.144 tokens y el pack Basalt almacena los pesos en MXFP4 con cache KV en int8.

La reedición de SummonGovernance no modifica el entrenamiento: interviene únicamente sobre filas de la matriz de salida `output` (MXFP8, 262.144 x 3.072, sin sesgo), de modo que el resto de tensores son idénticos byte a byte al pack sin editar. Consta de dos ediciones. La primera añade un vector `v` a la fila del token de cierre de razonamiento (token 35), ajustado por regresión ridge sobre 104.000 posiciones registradas, con objetivos de -6 en los primeros 60 tokens de pensamiento, rampa log-lineal hasta +14 a los 400 tokens, -4 dentro de respuestas y llamadas a herramientas, y 0 en el resto; el resultado en datos reservados es de -2,2 en 0-30 tokens de pensamiento, +7,1 en 100-300, +10,3 en 300-1.000, +11,5 más allá de 3.000 y -4,0 en respuestas de más de 400 tokens. La segunda resta una dirección `d` (con `h · d = 1,00 ± 0,06`) multiplicada por 6 en 17 filas de tokens de matización (Perhaps, Maybe, Possibly, Alternatively, But a inicio de frase, Wait, Hmm, Actually y sus variantes de mayúsculas y espacio), reduciendo su logit en 6,0 ± 0,23 y en 0 en el resto de tokens; esta edición reduce las muletillas de 81 a 14 en cuatro prompts pero no acorta por sí sola el razonamiento. El autor advierte de que un incremento constante sobre el token de cierre no funciona en este modelo, ya que +6 deja el razonamiento largo agotando el presupuesto y +8 cierra turnos cortos a los pocos tokens.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento acortado (etiquetas think), orientado a sesiones de agente.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Uso de herramientas y llamadas a función dentro de sesiones de agente: la model card documenta tramos de 20 a 150 tokens de pensamiento antes de cada llamada a herramienta, que conservan su longitud tras la edición.
- Razonamiento multipaso en sesiones largas de agente (con la salvedad de repetición indicada más abajo).
- Capacidad multilingüe: no disponible (no se declaran idiomas).
- Modelo abliterated: los rechazos por contenido sensible se han eliminado mediante modificación de pesos.
- Compatible con un presupuesto de razonamiento configurable mediante el parámetro `reasoning_effort: max`.

## Casos de uso

- Agentes de programación autónomos: el modelo puede integrarse como motor de un arnés de programación como Tephra, con ventana de 262.144 tokens para mantener el contexto de un repositorio y tool calling para ejecutar comandos y editar ficheros. La reducción del 76 % en tokens de pensamiento baja directamente el coste por tarea.
- Tareas de visión y documento: al soportar entrada de imagen y texto, puede usarse para extracción de información de capturas, diagramas y documentos escaneados combinada con razonamiento sobre el resultado.
- Atención al cliente automatizada: la ventana de 262.144 tokens permite conversaciones multi-turno muy largas sin recuperación externa, y la caché KV en int8 reduce el consumo de VRAM en sesiones extensas.
- Ejecución local de alta capacidad: con un modelo de 7B activos en MXFP4, puede desplegarse en una única RTX 5090 (32 GB) más 64 GB de RAM a unos 190 tok/s de decodificación, lo que permite prototipos de agentes sin GPU de centro de datos.
- Procesamiento de prompts largos en lote: con la configuración recomendada (`expert-cache`: 3770, `resident-budget-gib`: 40) el prefill de un prompt frío de 28.000 tokens se mide en torno a 12.750 tok/s, adecuado para tareas de resumen o análisis sobre documentos extensos.
- Generación de código y refactorización asistida: la combinación de tool calling, contexto largo y razonamiento acortado lo hace apto para pipelines de CI/CD donde el coste de tokens de pensamiento dominate el presupuesto.
- Investigación sobre control de razonamiento: las ediciones están documentadas con objetivos y mediciones, por lo que el pack sirve como referencia reproducible para técnicas de ajuste de filas de salida en modelos MoE.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (12 prompts x 2 semillas, valores por defecto del servidor Basalt: temperatura 1,0, top-k 20, top-p 0,95):

| Metrica | Fila sin editar | Este pack |
|---|---|---|
| Tokens de pensamiento | 32.696 | 7.800 |
| Respuestas verificables correctas | 13 de 14 | 13 de 14 |
| Ejecuciones que agotan el presupuesto de 6.000 tokens de pensamiento | 4 | 0 |
| Etiqueta de cierre de pensamiento dentro de una respuesta | 0 | 0 |

Repetición de muestreo sobre 32 segmentos de pensamiento reservados de sesiones de agente reales: 31.190 -> 8.454 tokens esperados de pensamiento (73 % menos). Los tramos de 20 a 150 tokens de pensamiento previos a una llamada a herramienta mantienen su longitud.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: el autor reporta ejecución en una RTX 5090 con 32 GB y 64 GB de RAM del sistema, con decodificación de aproximadamente 190 tok/s (medias de la prueba de referencia).
- Configuración recomendada de VRAM libre: `expert-cache` 4060 necesita unos 21 GB de VRAM libre al arranque; 3770 es la opción segura con unos 20 GB libres.
- Memoria RAM para expertos no residentes en GPU según `expert-cache`: 4060 -> 36,1 GB (140 expertos por capa en GPU); 3770 -> 37,0 GB (130); 3480 -> 38,0 GB (120); 2900 -> 39,9 GB (100); 2320 -> 41,9 GB (80, con presupuesto de 44 GiB).
- Ajuste de `resident-budget-gib`: un límite por debajo de 48 evita el diseño de todos los expertos en RAM; con `expert-cache auto` el motor puede intentar mantener todos los expertos en RAM y leer del SSD los que no caben, degradando el prefill a 150-540 tok/s.
- Throughput de prefill y generación medido por configuración: 4060 -> 15.306 tok/s de prefill y 114 tok/s de generación; 3770 -> 12.752 y 108; 3480 -> 13.605 y 104; 2900 -> 14.343 y 94; 2320 -> 13.001 y 76. El autor indica que las diferencias de prefill entre filas son mayoritariamente ruido.
- Límite superior: con `expert-cache` 4930 (170 expertos por capa) el prefill se parte en trozos de unos 1.024 tokens en lugar de 8.192 a 16.384; en sesiones reales de agente, las lecturas de prompts grandes (4.000+ tokens nuevos) bajan de 6.772 a 2.973 tok/s y la generación sube de 93 a 116 tok/s.
- Opciones de despliegue: motor Basalt (comando `basalt serve Mistral-5-Nano-95B-A7B-Preview-abliterated-short-thinking-MXFP4.basalt --kv int8 --max-context 262144 --spec 4 --expert-cache 3770 --resident-budget-gib 40`), con decodificación especulativa de 4 tokens (`--spec 4`). Existe una versión GGUF para llama.cpp en repositorio separado. No se documentan despliegues en vLLM, TGI ni Ollama.
- Diagnóstico: buscar `prompt path: passes of` en el registro del motor para comprobar si el prefill se está troceando.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Razonamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (SummonGovernance) | 95B / 7B | 262.144 | Acortado (~76 % menos tokens) | mistral-5-ecosystem-open-weight-license | Pack Basalt MXFP4 y GGUF; 11.303 descargas, 3 likes |
| mrfakename/NemoChonk-Nano-95B-A7B-Preview-abliterated | 95B / 7B | no disponible | Sin edición (32.696 tokens de pensamiento en la misma prueba) | no disponible | Repositorio base en Hugging Face |
| Mistral NemoChonk-Nano-95B-A7B-Preview (original) | 95B / no disponible | no disponible | no disponible | mistral-5-ecosystem-open-weight-license (enlace de licencia apunta a este repositorio) | Repositorio en Hugging Face |

No se dispone de resultados de benchmarks de terceros ni de comparaciones con modelos de tamaño equivalente para esta ficha.

## Limitaciones y advertencias

- Repetición en sesiones largas: en sesiones de agente prolongadas el modelo puede repetir el mismo pensamiento corto o ejecutar los mismos comandos sin progresar. El autor lo observó antes y después de la edición de pensamiento corto, por lo que la edición puede no ser la causa; no hay una cifra fiable de frecuencia. Mitigación: detener la ejecución y sugerir el siguiente paso, compactar el historial o iniciar sesión nueva, y supervisar ejecuciones largas no atendidas.
- La edición de pensamiento corto depende del estado: un incremento constante sobre el token de cierre no funciona (+6 agota el presupuesto, +8 cierra turnos cortos), lo que limita la portabilidad de la técnica a otras cuantizaciones o versiones.
- Modelo abliterated: los rechazos por contenido sensible están suprimidos mediante modificación de pesos; no hay filtros de seguridad garantizados y el operador debe añadir su propia moderación.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o calibración; el modelo se comporta como un modelo de lenguaje de gran tamaño sin salvaguardas de contenido.
- Idiomas soportados no declarados en la model card: no se puede asumir cobertura multilingüe fiable.
- Licencia: mistral-5-ecosystem-open-weight-license, con condiciones específicas de uso comercial que deben revisarse en el enlace antes de desplegar; el autor la etiqueta como `other`.
- Requisitos de memoria elevados: el pack ocupa 59,2 GB y necesita dividir expertos entre GPU y RAM; sin la configuración de `expert-cache` y `resident-budget-gib` el rendimiento de prefill cae drásticamente al leer expertos del SSD.
- Las cifras de rendimiento se midieron con una sola ejecución por configuración según admite el autor, por lo que las diferencias de prefill entre configuraciones no son significativas.
- Las pruebas del pack usan prompts individuales o sesiones grabadas, que no reproducen el problema de repetición observado en sesiones reales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SummonGovernance/Mistral-5-Nano-95B-A7B-abliterated-short-thinking-Basalt
- Version GGUF para llama.cpp: https://huggingface.co/SummonGovernance/Mistral-5-Nano-95B-A7B-abliterated-short-thinking-GGUF
- Modelo base: https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-abliterated
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Motor Basalt: https://github.com/jesdga95/basalt
- Arnés de programación Tephra: https://github.com/summonlabs/tephra
