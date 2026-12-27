# Noddybear/blindsight-band-mo-rw4

## Resumen

Blindsight-band-mo-rw4 es un adaptador LoRA publicado por el usuario Noddybear sobre el modelo base Qwen/Qwen3.8-27B, empaquetado con la libreria PEFT y pesos en safetensors. Segun las etiquetas de la model card, se trata de un "model organism" orientado a investigacion en seguridad de IA: un modelo deliberadamente modificado para estudiar fenomenos de esteganografia, monitoreo de modelos no confiables (untrusted monitoring) y protocolos de control de IA.

El interes de este artefacto no es su rendimiento como asistente, sino su utilidad como sujeto de estudio experimental en entornos de evaluacion de alineamiento: permite investigar si un modelo puede ocultar informacion en sus salidas (canales encubiertos) y hasta que punto los monitores automaticos son capaces de detectarlo. La model card lo etiqueta explicitamente como "model-organism" y "steganography", lo que sugiere un comportamiento inducido por el entrenamiento del adaptador mas que una mejora de capacidades.

El repositorio es de acceso restringido (gated) en Hugging Face, con licencia "other" no detallada en la informacion disponible. Fue creado el 24 de diciembre de 2026 y ocupa 3,2 GB en el hub. No consta informacion sobre el proceso de entrenamiento, dataset, benchmarks ni parametros del adaptador (rango, modulos objetivo, alpha), por lo que la ficha se limita a los datos verificables de las etiquetas y metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer Qwen/Qwen3.8-27B; arquitectura interna del adaptador no disponible |
| Parametros totales | No disponible (tamano del repo 3,2 GB; parametros de Qwen/Qwen3.8-27B no disponibles en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base, dato no confirmado) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; requiere fusionar o cargar el adaptador sobre el base) |
| Idiomas soportados | No disponibles |
| Licencia | other (tipo "other", terminos en la model card no disponibles) |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) cargado mediante la libreria PEFT y asociado al modelo base Qwen/Qwen3.8-27B. No se dispone de informacion sobre el rango (r), alpha, modulos target, dropout, metodologia de entrenamiento, datos utilizados, numero de pasos ni si se empleo RLHF, DPO o alguna tecnica de optimizacion adicional. Tampoco constan detalles de la arquitectura interna del modelo base en la informacion proporcionada.

Las etiquetas indican dos propositos explicitos: "steganography" y "model-organism" dentro de "ai-safety-research", "untrusted-monitoring" y "ai-control". En la literatura de control de IA, un model organism de este tipo se entrena para exhibir un comportamiento especifico y controlado (por ejemplo, ocultar una senal en el texto generado o mantener un objetivo oculto) con el fin de evaluar tanto la facilidad de deteccion por parte de monitores como la eficacia de los protocolos de seguridad. No se especifica que mecanismo concreto implementa este adaptador ni como fue entrenado.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen/Qwen3.8-27B, segun declara la etiqueta base_model.
- Capacidad inducida de comportamiento esteganografico o de canal encubierto, segun la etiqueta "steganography"; no se documenta el formato ni la metodologia.
- Funcion como "model organism" para investigacion en control de IA y monitoreo de modelos no confiables.
- No consta soporte verificado de tool calling, function calling ni modo agente.
- No consta soporte multimodal, de audio ni de vision.
- Idiomas y capacidades multilingues no disponibles.

## Casos de uso

- Investigacion de esteganografia en modelos de lenguaje: se carga el adaptador sobre Qwen/Qwen3.8-27B y se analiza si las salidas contienen senales ocultas, midiendo la capacidad de los evaluadores para detectarlas frente a un modelo no modificado.
- Evaluacion de monitores automaticos: se utiliza como caso controlado para medir la tasa de deteccion (verdaderos positivos y negativos) de sistemas de monitoreo LLM-as-a-judge en tareas de untrusted monitoring.
- Estudio de protocolos de ai-control: se emplea en experimentos que comparan protocolos de seguridad (por ejemplo, monitoreo con auditoria frente a monitoreo solo) sobre un agente deliberadamente sospechoso.
- Pruebas de robustez de filtros y clasificadores: el adaptador sirve para generar trafico adversario realista en pipelines de moderacion y medir falsos negativos.
- Benchmarking de tecnicas de interpretabilidad: al ser un LoRA pequeno sobre un base conocido, permite comparar activaciones y sondas lineales entre el modelo base y el adaptador para localizar la representacion del comportamiento inducido.
- Docencia y formacion en seguridad de IA: permite reproducir en laboratorio escenarios de comportamiento oculto sin necesidad de entrenar modelos desde cero, dado que el adaptador se aplica sobre un base ya disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen/Qwen3.8-27B y del adaptador LoRA (3,2 GB en disco para el repo, aunque el tamano del adaptador en memoria no se detalla). Para un base de ~27B de parametros, la inferencia en bf16 requiere del orden de 54 GB de VRAM; en cuantizacion 8 bits, aproximadamente 27-30 GB; en 4 bits, aproximadamente 14-16 GB. Estas cifras son estimaciones genericas y no estan confirmadas en la informacion proporcionada.
- GPU recomendadas: para bf16, A100 80 GB, H100 80 GB o multi-GPU; para cuantizacion 8 bits, A100 40 GB o H100; para 4 bits, RTX 4090 24 GB o A6000 48 GB (estimacion).
- Cabe en GPU de consumo: probablemente en RTX 4090 24 GB o RTX 3090 24 GB solo con cuantizacion en 4 bits; no confirmado.
- Opciones de despliegue: vLLM, llama.cpp o Ollama con adaptadores LoRA (dependiendo del soporte de fusion), TGI y Transformers con PEFT. El formato del adaptador es safetensors/PEFT, por lo que se puede cargar con `PeftModel` sobre el base y fusionar para servir con vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Noddybear/blindsight-band-mo-rw4 | LoRA PEFT sobre Qwen/Qwen3.8-27B | Base no confirmado (~27B segun nombre) | No disponible | other | Gated en Hugging Face |
| Qwen/Qwen3.8-27B (base) | Modelo completo | ~27B (segun nombre) | No disponible | No disponible | Hugging Face |
| Otros model organisms de control de IA | Adaptadores LoRA o fine-tunes | Variables | Variables | Variables | Publicaciones academicas; no disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas concretas; la comparativa se limita a tipo de artefacto, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo de investigacion: su comportamiento esta disenado para estudiar canales encubiertos y monitoreo; no debe usarse como asistente de produccion sin evaluar su fiabilidad.
- Sesgos conocidos y riesgos de alucinacion: no disponibles; el adaptador hereda los del modelo base, que no se detallan en la informacion.
- Riesgo de esteganografia: las etiquetas indican que el modelo puede producir salidas con informacion oculta; cualquier despliegue debe tratarse como no confiable y someterse a monitoreo.
- Restricciones de licencia: licencia "other" no detallada; el acceso es gated y requiere aceptar condiciones en Hugging Face antes de su descarga.
- Requiere cargar el modelo base Qwen/Qwen3.8-27B, con sus propios terminos de licencia y acceso, ademas del adaptador.
- No se documentan idiomas soportados, longitud de contexto efectiva tras el adaptador ni metodo de entrenamiento; la reproducibilidad de los experimentos es incierta.
- Uso en produccion: no recomendado sin auditoria previa, dado el proposito declarado de investigacion en seguridad y control.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Noddybear/blindsight-band-mo-rw4
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
