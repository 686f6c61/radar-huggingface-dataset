# wisedew85/kanana-1.5-8b-instruct-2505-Persona-LORA

## Resumen

`kanana-1.5-8b-instruct-2505-Persona-LORA` es un ajuste fino (adaptador LoRA) publicado por el usuario `wisedew85` sobre el modelo base `kakaocorp/kanana-1.5-8b-instruct-2505`, desarrollado originalmente por Kakao Corp. El nombre sugiere un ajuste orientado a personalidad o rol ("Persona"), aunque la model card no documenta el dataset, el objetivo ni los hiperparametros empleados.

El repositorio ocupa 0,1 GB, tamaño coherente con pesos de adaptador LoRA en lugar de un modelo completo de 8.000 millones de parametros. Se entrenó con Unsloth y las librerías TRL, y se distribuye en formato safetensors bajo licencia Apache 2.0, con etiqueta de idioma `en`.

Su relevancia practica es limitada por el momento: registra 0 descargas y 0 likes, no incluye ejemplos de uso, evaluación ni datos de entrenamiento, y su model card es la plantilla por defecto de Unsloth. Debe tratarse como un experimento personal no validado, cuyo interés principal es servir como plantilla de cómo se estructura un adaptador LoRA sobre Kanana 1.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (etiqueta `llama` en la model card); arquitectura concreta del adaptador no disponible |
| Parametros totales | No disponible (el repo de 0,1 GB corresponde a un adaptador LoRA; el modelo base se denomina 8b) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `kakaocorp/kanana-1.5-8b-instruct-2505`, un modelo de la familia Kanana 1.5 de Kakao Corp. etiquetado como `llama` en los tags del repo. El ajuste se realizó con Unsloth, que según la model card permite un entrenamiento "2x faster", y con TRL; no se especifica si se aplicó RLHF, DPO u otra fase de alineamiento adicional tras el ajuste.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la longitud de secuencia usada ni los hiperparametros del LoRA (rango, alpha, modulos objetivo). Tampoco se documentan innovaciones tecnicas ni detalles de decodificacion. La ausencia de estos datos impide reproducir el ajuste o evaluar su calidad de forma objetiva.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base instruido.
- Ajuste orientado a "Persona" segun el nombre del repositorio, aunque no se detalla que personaje, estilo o comportamiento concreto se ha inducido.
- Compatibilidad declarada con `text-generation-inference` y `endpoints_compatible` en los tags.
- Carga mediante la libreria `transformers` y, presumiblemente, mediante PEFT/LoRA al ser un adaptador.
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling ni agentes.
- No se indica soporte de modo de razonamiento ni etiquetas think.

## Casos de uso

- Experimentacion con personalidad conversacional: aplicar el adaptador sobre el modelo base con PEFT para obtener respuestas con un estilo o rol concreto en prototipos de chatbot en ingles.
- Base para nuevos ajustes LoRA: reutilizar el pipeline Unsloth + TRL documentado como punto de partida para afinar Kanana 1.5 en tareas especificas.
- Evaluacion comparativa de adaptadores: medir con un conjunto propio si el ajuste de persona degrada capacidades generales del modelo base.
- Generacion de dialogos sinteticos con voz consistente: producir textos de entrenamiento con un tono uniforme para tareas de anotacion o aumentacion de datos.
- Pruebas de despliegue con TGI: validar la integracion del adaptador en un servidor de inferencia compatible con endpoints antes de llevarlo a produccion.
- Demostraciones academicas de ajuste eficiente: ilustrar el flujo completo de un LoRA sobre un modelo de 8.000 millones de parametros con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa aproximadamente 0,1 GB; la VRAM real depende del modelo base de 8.000 millones de parametros sobre el que se aplique.
- Inferencia del modelo base en BF16: del orden de 16 GB de VRAM, por lo que requiere GPU de gama alta (A100 40 GB, H100, L40S) o consumer con 24 GB (RTX 3090/4090) en configuraciones ajustadas.
- Con cuantizacion de 8 bits: aproximadamente 8-10 GB de VRAM; con 4 bits: aproximadamente 5-6 GB, lo que permite ejecutarlo en RTX 3060 12 GB, RTX 4070 o superiores.
- Opciones de despliegue: `transformers` con PEFT para cargar el adaptador; vLLM y TGI admiten adaptadores LoRA, aunque su compatibilidad concreta con este repo no esta verificada; llama.cpp/Ollama requeririan fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| wisedew85/kanana-1.5-8b-instruct-2505-Persona-LORA | Adaptador LoRA sobre base de 8b | No disponible | Apache 2.0 | Hugging Face, 0 descargas | Sin evaluacion ni documentacion de entrenamiento |
| kakaocorp/kanana-1.5-8b-instruct-2505 | 8b (base) | No disponible | No disponible en esta informacion | Hugging Face (Kakao Corp.) | Modelo original instruido; referencia obligada |
| Llama 3.1 8B Instruct | 8.000 millones | 128.000 tokens | Licencia Llama 3.1 | Amplia | Alternativa generalista con ecosistema maduro |
| Qwen 2.5 7B Instruct | 7.600 millones | 128.000 tokens | Apache 2.0 | Amplia | Alternativa apache con buen rendimiento en codigo y multilingue |

La comparativa con Llama 3.1 8B y Qwen 2.5 7B es orientativa: no hay datos de benchmarks del adaptador que permitan establecer diferencias de rendimiento reales.

## Limitaciones y advertencias

- No existe informacion sobre el dataset de ajuste, por lo que se desconocen sesgos introducidos por el mismo.
- Riesgo de alucinacion no evaluado; el modelo base instruido puede inventar hechos y el ajuste de persona podria agravarlo si el dataset contiene afirmaciones no verificadas.
- Idioma limitado a ingles segun los metadatos; el comportamiento en castellano no esta documentado.
- El repositorio no indica la longitud de contexto efectiva tras el ajuste; puede diferir del modelo base.
- Licencia Apache 2.0 declarada en el repo, pero conviene verificar las condiciones de uso del modelo base Kanana 1.5 antes de un uso comercial.
- Es un adaptador: no funciona de forma autonoma, requiere cargar `kakaocorp/kanana-1.5-8b-instruct-2505` y aplicar los pesos LoRA con PEFT.
- Sin descargas ni validacion comunitaria; no apto para produccion sin evaluacion interna previa.
- La model card es la plantilla por defecto de Unsloth y no incluye instrucciones de uso ni ejemplos de prompts.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wisedew85/kanana-1.5-8b-instruct-2505-Persona-LORA
- Modelo base: https://huggingface.co/kakaocorp/kanana-1.5-8b-instruct-2505
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (libreria de ajuste de transformers): https://github.com/huggingface/trl
- Text Generation Inference: https://github.com/huggingface/text-generation-inference
