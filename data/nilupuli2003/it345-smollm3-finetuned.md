# Nilupuli2003/it345-smollm3-finetuned

## Resumen

`Nilupuli2003/it345-smollm3-finetuned` es un adaptador LoRA publicado en Hugging Face por el usuario Nilupuli2003, obtenido mediante ajuste fino supervisado sobre el modelo base `HuggingFaceTB/SmolLM3-3B` de Hugging Face. No se trata de un modelo con pesos completos, sino de un conjunto de pesos de adaptador gestionado con la libreria PEFT (version 0.21.2), pensado para cargarse junto al modelo base y modificar su comportamiento en la tarea de generacion de texto conversacional. El repositorio ocupa 0,1 GB, lo que es coherente con un adaptador LoRA de rango bajo sobre un transformer de 3.000 millones de parametros.

El modelo hereda del base la arquitectura transformer de SmolLM3-3B y su ventana de contexto, aunque la model card del adaptador no documenta ningun detalle al respecto: practicamente todos los campos del README son plantillas sin rellenar. No hay informacion sobre datos de entrenamiento, hiperparametros, evaluacion, licencia ni idiomas. Es relevante ahora unicamente como ejemplo de adaptador comunitario recien publicado (24 de diciembre de 2026) con cero descargas y cero likes, por lo que debe tratarse como un artefacto experimental sin validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer SmolLM3-3B |
| Parametros totales | Adaptador LoRA de tamano no disponible; modelo base de 3B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |
| Libreria | peft 0.21.2 con transformers |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-generation (conversational) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango (la etiqueta `lora` figura en los tags del repositorio) que se aplica sobre las capas del modelo base `HuggingFaceTB/SmolLM3-3B`. No se publica el rango, el alpha, las capas objetivo ni el numero de parametros entrenados. Al ser pesos PEFT, el despliegue requiere cargar primero el modelo base y despues enganchar el adaptador mediante `PeftModel.from_pretrained`, o bien fusionarlo con `merge_and_unload()` para producir un checkpoint completo.

No hay informacion sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset, la existencia de RLHF o DPO, ni sobre innovaciones tecnicas. El unico dato de infraestructura es la version de PEFT (0.21.2). La model card incluye la referencia generica al calculo de emisiones de Lacoste et al. (2019), que es parte de la plantilla estandar de Hugging Face y no aporta datos reales del entrenamiento.

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado (`text-generation`, tag `conversational`).
- Herencia de las capacidades del modelo base SmolLM3-3B, si bien no se documenta cuales se preservan tras el ajuste fino.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo pensamiento, vision, audio): no disponibles.
- Al ser un adaptador LoRA, permite fusionarse con el base y cuantizarse posteriormente, pero no se han publicado recetas al respecto.

## Casos de uso

- Prototipado de asistentes conversacionales: el adaptador puede cargarse sobre SmolLM3-3B en un entorno de desarrollo para probar un tono o dominio concreto sin duplicar el coste de almacenamiento del modelo completo, dado que solo pesa 0,1 GB.
- Investigacion academica sobre ajuste fino con LoRA: sirve como caso de estudio reproducible de un fine-tuning comunitario sobre un modelo de 3B con PEFT 0.21.2, util para comparar hiperparametros y tecnicas de adaptacion.
- Experimentacion en entornos con VRAM limitada: al mantener congelado el base y entrenar solo el adaptador, el flujo de trabajo es viable en una GPU de consumo de 16-24 GB con cuantizacion de 8 o 4 bits del modelo base.
- Base para ajustes posteriores en cascada: un investigador puede partir de este adaptador y continuar el entrenamiento con su propio dataset, reutilizando los pesos LoRA ya aprendidos.
- Evaluacion de riesgos de artefactos no documentados: util como ejemplo de por que conviene auditar las model cards antes de integrar modelos de la comunidad en pipelines, dado que todos los campos estan sin rellenar.
- Demostracion tecnica de despliegue PEFT: permite ilustrar el flujo `AutoModelForCausalLM` + `PeftModel` + `merge_and_unload()` en documentacion o formacion interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3B requiere aproximadamente 6 GB en FP16/BF16, unos 3,5-4 GB en cuantizacion de 8 bits y unos 2-2,5 GB en 4 bits; el adaptador LoRA anade un consumo despreciable (0,1 GB en disco).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para servidores; RTX 4090, RTX 4080, RTX 3090 y RTX 4070 Ti para estaciones de trabajo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4 u 8 bits, y en tarjetas de 16-24 GB sin cuantizar.
- Opciones de despliegue: transformers con PEFT (carga directa del adaptador), vLLM (previa fusion del adaptador), llama.cpp u Ollama (requiere convertir a GGUF tras fusionar), TGI (previa fusion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nilupuli2003/it345-smollm3-finetuned | Adaptador sobre base de 3B | No disponible | No disponible | Hugging Face, 0 descargas |
| HuggingFaceTB/SmolLM3-3B (base) | 3B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face, modelo oficial |
| Otros adaptadores LoRA de 3B en la comunidad | Adaptador sobre base de 3B | No disponible | Variable | Hugging Face, disponibilidad variable |

El unico comparable directo es el modelo base, del que este adaptador depende obligatoriamente. No se dispone de datos de rendimiento de ninguno de los dos en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card esta completamente sin rellenar: no hay datos de entrenamiento, evaluacion, uso previsto ni limitaciones declaradas por el autor.
- Licencia no disponible: no puede asumirse permisos de uso comercial; es imprescindible consultar la licencia del modelo base SmolLM3-3B antes de cualquier despliegue.
- Riesgo de alucinacion: no evaluado; al no haber benchmarks ni pruebas de calidad, no hay evidencia de que el ajuste fino mejore la fidelidad del base.
- Idiomas no documentados: no puede asumirse soporte multilingue ni un rendimiento concreto en castellano.
- Sesgos conocidos: no disponibles; al desconocerse el dataset de ajuste, no se puede descartar la introduccion de sesgos o de comportamientos indeseados durante el fine-tuning.
- Artefacto sin traccion: cero descargas y cero likes en el momento de la consulta, sin validacion de la comunidad.
- Riesgo de seguridad de la cadena de suministro: los pesos safetensors de un adaptador comunitario deben auditarse y cargarse con `trust_remote_code` desactivado salvo revision previa.
- No es un modelo autonomo: sin el base SmolLM3-3B no funciona, y la fusion del adaptador puede alterar el comportamiento del base de forma no documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Nilupuli2003/it345-smollm3-finetuned
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Referencia citada en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental: https://mlco2.github.io/impact
- Libreria PEFT: https://github.com/huggingface/peft
