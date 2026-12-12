# SusanHill/zils-mini-v1

## Resumen

zils-mini-v1 es un modelo de lenguaje publicado en Hugging Face por el usuario SusanHill bajo licencia Apache 2.0. Se trata de un fine-tune de "d3-mini" sobre lo que la model card describe como "the current soup for the Zils soup pool", una formulacion que sugiere una tecnica de model soup (promediado de pesos de varios checkpoints) aplicada a un modelo base denominado d3-mini. No se especifica quien es el desarrollador original del modelo base ni que arquitectura emplea.

El repositorio contiene pesos en formato safetensors con 4.539.265.536 parametros totales (aproximadamente 4,54 mil millones) y un tamano de 18,2 GB, lo que es coherente con pesos en precision bf16 o fp16. El modelo se publico el 11 de noviembre de 2026 y se actualizo al dia siguiente, sin descargas ni likes registrados hasta la fecha de consulta.

La informacion disponible es muy limitada: la model card apenas ocupa dos lineas y no detalla arquitectura, datos de entrenamiento, contexto, idiomas ni capacidades. Esta ficha recoge unicamente los datos verificables del repositorio y marca explicitamente como "no disponible" todo aquello que el autor no ha documentado. Por su tamano, el modelo encaja en la categoria de modelos pequenos-medios aptos para inferencia en GPU de consumo con cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer decoder-only, sin confirmar) |
| Parametros totales | 4.539.265.536 (aprox. 4,54 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors; no hay GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Por el numero de parametros (4,54 mil millones) y el formato de pesos, es plausible que se trate de un transformer decoder-only de escala similar a modelos de 3-4B con embedding ampliado o a un 7B reducido, pero no hay confirmacion en la informacion proporcionada. El nombre "d3-mini" sugiere un modelo base de una familia denominada d3, de la que tampoco se aportan referencias.

Respecto al entrenamiento, la unica indicacion es que se trata de un fine-tune del "current soup for the Zils soup pool", es decir, un ajuste sobre una combinacion por promediado de pesos (model soup) de la familia Zils. No se especifica el volumen de tokens de entrenamiento, la composicion del dataset, si hubo RLHF, DPO o cualquier otra etapa de alineamiento, ni si se emplearon tecnicas como decodificacion especulativa o atencion lineal. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto: capacidad esperable en un modelo de esta familia, aunque no documentada por el autor.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Vision: no disponible; el repositorio solo contiene pesos de lenguaje.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se declara lista de idiomas.
- Modo thinking o etiquetas think: no disponible.
- Audio: no disponible.

## Casos de uso

Dado que el autor no documenta capacidades concretas, los siguientes casos son escenarios plausibles para un modelo de 4,5B parametros con licencia Apache 2.0, no usos verificados:

- Prototipado local de asistentes conversacionales: el tamano de 4,54B permite ejecutar el modelo en una GPU de consumo con cuantizacion, lo que facilita iterar sobre prompts y flujos de dialogo sin coste de API.
- Fine-tuning especifico de dominio: al ser un modelo pequeno y con licencia permisiva, sirve como base para ajustes supervisados en tareas acotadas (clasificacion, extraccion, resumen) con requisitos de computo moderados.
- Generacion de texto en entornos con restricciones de privacidad: al poder desplegarse on-premise, es adecuado para procesar documentos sensibles sin enviarlos a servicios externos.
- Experimentacion academica: util como linea base en estudios comparativos de tecnicas de model soup y fine-tuning, dado que el autor lo presenta explicitamente como un fine-tune sobre un soup.
- Tareas de reescritura y resumen de documentos: un modelo de esta escala suele manejar resumenes extractivos y abstractivos de textos cortos y medios, aunque la longitud de contexto no esta documentada.
- Integracion en pipelines de generacion aumentada por recuperacion (RAG): puede emplearse como generador en sistemas RAG sencillos, siempre que se valide su calidad y su ventana de contexto real antes de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 9-10 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 12-14 GB para contexto moderado.
- VRAM estimada con cuantizacion de 8 bits: en torno a 5-6 GB de pesos.
- VRAM estimada con cuantizacion de 4 bits: en torno a 3-4 GB de pesos, aunque el autor no publica versiones GGUF ni cuantizadas.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 para inferencia en precision completa; RTX 3090/4080 o superiores para cuantizacion.
- GPU de consumo: cabe en tarjetas con 12 GB o mas en bf16 con contexto corto, y en tarjetas de 8 GB con cuantizacion de 4 bits (requiere convertir los pesos, ya que no hay GGUF publicado).
- Opciones de despliegue: vLLM, TGI o llama.cpp/Ollama tras conversion a GGUF; al no haber formatos preconvertidos, el usuario debe realizar la conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos de rendimiento del modelo que permitan una comparacion rigurosa. A modo orientativo por escala y licencia:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-mini-v1 | 4,54B | no disponible | Apache 2.0 | Hugging Face |
| Modelos de ~4B de familias establecidas (p. ej. variantes mini de Llama, Qwen o Phi) | 3-4B | 8K-128K segun familia | licencias variables | Hugging Face |
| Modelos de ~7B de codigo abierto | 6-8B | 4K-32K segun familia | Apache 2.0 o similar | Hugging Face |

La comparacion cuantitativa con alternativas concretas no esta disponible porque el autor no publica evaluaciones.

## Limitaciones y advertencias

- Documentacion minima: la model card no describe arquitectura, datos de entrenamiento ni evaluaciones, lo que impide valorar su calidad antes de usarlo.
- Riesgo de alucinacion: no evaluado; en modelos de esta escala sin alineamiento documentado el riesgo suele ser alto en tareas factuales.
- Sesgos: no documentados; al desconocerse la composicion del dataset no puede estimarse el sesgo de genero, idioma o dominio.
- Idiomas: no se declara soporte multilingue; el rendimiento fuera del ingles (si el entrenamiento fue predominantemente en ingles) es incierto.
- Contexto: se desconoce la ventana maxima; asumir contextos largos sin verificacion puede provocar degradacion silenciosa.
- Licencia: Apache 2.0 permite uso comercial y modificacion, pero el usuario debe verificar que los pesos base de "d3-mini" y del "soup" de origen tengan licencias compatibles.
- Procedencia: el autor no referencia el modelo base ni los checkpoints promediados, lo que dificulta la trazabilidad y la reproducibilidad.
- Produccion: sin benchmarks ni pruebas de robustez, no se recomienda su uso en sistemas criticos sin una evaluacion propia previa.

## Enlaces

- Hugging Face: https://huggingface.co/SusanHill/zils-mini-v1
- Paper, blog o repositorio del modelo base: no disponible
- Demos: no disponible
