# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v2

## Resumen

`halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v2` es un adaptador LoRA de ajuste supervisado (SFT) publicado por el usuario roger33303 en Hugging Face. Segun el nombre del repositorio, se construye sobre el modelo base gpt-oss-20b de OpenAI y se entrena con TRL para cubrir supuestas carencias relacionadas con el Reglamento europeo de IA (EU AI Act). No se trata de un modelo entrenado desde cero, sino de un fine-tuning de bajo rango sobre un modelo ya existente.

La model card es practicamente autonoma: no declara modelo base explicito (el campo aparece como `None`), no indica licencia, idiomas, composicion del dataset ni hiperparametros de entrenamiento. El repositorio ocupa 240,8 GB, un tamano desproporcionado para un LoRA convencional y compatible con haber almacenado pesos completos o checkpoints intermedios en lugar de solo los adaptadores.

Por su naturaleza experimental (cero descargas, un solo "like", sin pipeline declarado) y la ausencia de documentacion tecnica, debe tratarse como un artefacto de investigacion no validado. Es relevante unicamente como ejemplo de fine-tuning orientado a cumplimiento normativo europeo, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente la del modelo base gpt-oss-20b; no confirmada) |
| Parametros totales | no disponible (el nombre sugiere 20B en el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card incluye un campo `licence: license` sin contenido) |
| Formato de pesos | safetensors (tag declarado); repo de 240,8 GB |
| Libreria | transformers |
| Framework de entrenamiento | TRL 1.14.2, Transformers 5.24.1, PyTorch 2.11.0+cu130 |
| Metodo de ajuste | SFT con LoRA (segun nombre del repositorio) |
| Modelo base | no disponible (campo `None` en la model card) |

## Arquitectura y entrenamiento

No se dispone de informacion verificable sobre la arquitectura interna. El nombre del repositorio indica que parte de gpt-oss-20b, un modelo de OpenAI, pero la model card no lo confirma y el campo de modelo base figura como `None`. Tampoco se detalla si el modelo base es un transformer denso o una mezcla de expertos, ni su ventana de contexto original.

El entrenamiento se realizo con TRL mediante SFT (supervised fine-tuning). No se especifican el numero de tokens de entrenamiento, la composicion del dataset, la presencia de RLHF o DPO, el rango y alpha del LoRA, la tasa de aprendizaje ni el numero de epochs. La unica informacion tecnica concreta son las versiones de framework (TRL 1.14.2, Transformers 5.24.1, PyTorch 2.11.0+cu130, Datasets 5.0.1, Tokenizers 0.23.1). El tag `hf_jobs` sugiere que el entrenamiento se ejecuto en la infraestructura gestionada de Hugging Face.

## Capacidades

- Generacion de texto conversacional mediante `pipeline("text-generation")`, segun el ejemplo de la model card.
- Ajuste orientado a cubrir carencias de cumplimiento del EU AI Act (deducido del nombre; no documentado).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre fine-tuning para cumplimiento normativo: el modelo puede servir como punto de partida para estudiar como se aplica SFT a requisitos del EU AI Act, aunque su eficacia no esta documentada.
- Experimentacion con adaptadores LoRA sobre gpt-oss-20b: util para comparar tecnicas de ajuste de bajo rango frente a otros adaptadores publicos.
- Reproduccion de pipelines TRL: las versiones de framework declaradas permiten reconstruir el entorno de entrenamiento y auditar el proceso.
- Docencia y formacion: ejemplo de model card incompleta que ilustra la importancia de documentar modelo base, licencia y dataset.
- Pruebas de integracion con `transformers`: el snippet de la model card permite verificar rapidamente si el artefacto carga correctamente en un entorno local.
- Evaluacion de riesgos de modelos no auditados: util como caso de estudio en revisiones de gobernanza de IA antes de adoptar artefactos de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Si el modelo base es de 20B parametros, en FP16 requeriria aproximadamente 40 GB de VRAM; en cuantizacion de 4 bits, alrededor de 10-12 GB. Estas cifras son estimaciones genericas y no estan confirmadas para este artefacto.
- GPU recomendadas: no disponible. Para un modelo de 20B en precision completa se requeririan A100 80GB o H100; en cuantizacion podria caber en RTX 4090 (24 GB) o RTX 3090.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: transformers (unica libreria declarada); vLLM, llama.cpp, Ollama y TGI no estan verificados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado adaptadores comparables publicados con la misma finalidad (SFT para EU AI Act sobre gpt-oss-20b) en la informacion proporcionada. Como referencia generica, podria compararse con el propio gpt-oss-20b base de OpenAI, pero no se dispone de sus especificaciones en esta ficha.

## Limitaciones y advertencias

- Model card practicamente vacia: sin modelo base, licencia, idiomas ni dataset declarados.
- Licencia sin especificar: imposible determinar si se permite uso comercial.
- Cero descargas y un solo "like": sin validacion por parte de la comunidad.
- Repositorio de 240,8 GB: el peso sugiere que puede contener pesos completos o checkpoints, no solo adaptadores LoRA; conviene inspeccionar los archivos antes de descargar.
- Riesgo de alucinacion: no evaluado.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto e idioma: no documentadas.
- El nombre sugiere un objetivo de cumplimiento normativo que no se verifica en la documentacion; no debe asumirse conformidad con el EU AI Act por el nombre del repositorio.
- No apto para produccion sin auditoria previa del artefacto, del dataset y del proceso de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v2
- Repositorio TRL: https://github.com/huggingface/trl
- Perfil del autor: https://huggingface.co/roger33303
