# vikassridhar/Hy4.1-flash-Abliterated-EXL3-4.0bpw

## Resumen

Hy4.1-flash-Abliterated-EXL3-4.0bpw es una variante modificada del modelo multimodal `tencent/Hy4.1-flash`, publicada por el usuario vikassridhar en Hugging Face. El modelo base es un transformer de tipo mezcla de expertos (MoE) con arquitectura `hy_v4_flash`, aproximadamente 41.167 millones de parametros segun los metadatos del Hub, y una ventana de contexto que no se detalla en la informacion disponible.

La modificacion principal es una ablacion direccional (abliteration) aplicada mediante la herramienta Lucid, que reduce sustancialmente la alineacion de seguridad del checkpoint original para permitir el estudio de mecanismos de rechazo, interpretabilidad y red-teaming. El autor indica que el repositorio contiene los pesos BF16 completos del modelo editado, aunque el identificador del repositorio incluye la etiqueta `EXL3-4.0bpw`, que sugiere una cuantizacion EXL3 de 4 bits por peso.

La relevancia practica de esta ficha es limitada: se trata de un modelo con muy pocas descargas y sin resultados de benchmarks publicados, orientado exclusivamente a investigacion de seguridad y no recomendado para despliegue en produccion sin capas adicionales de moderacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`hy_v4_flash`), con atencion y MLP de expertos enrutados |
| Parametros totales | 41.167.046.773 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado); etiqueta EXL3 4.0 bpw en el nombre del repositorio; el autor menciona una cuantizacion Q4_K_M del modelo base como proxy de evaluacion |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (hereda la del modelo base `tencent/Hy4.1-flash`) |
| Formato de pesos | safetensors (132 shards BF16) |
| Tamano del repositorio | 115,5 GB |
| Modo de inferencia | image-text-to-text, conversational, text-generation |
| Etiquetas | abliterated, uncensored, moe, multimodal, bf16 |

## Arquitectura y entrenamiento

El modelo base `tencent/Hy4.1-flash` es un transformador de mezcla de expertos multimodal (`hy_v4_flash`) capaz de procesar texto e imagen. El checkpoint editado conserva la configuracion del modelo base, el tokenizer y la plantilla de chat, y publica 132 shards de safetensors en BF16 con 1.968 tensores indexados en `model.safetensors.index.json`.

El proceso de edicion es una ablacion direccional aplicada con Lucid. Se emplea una base ortonormal de rango 2 (`local`) sobre las familias `chat` y `think`, con la transformacion `W' = W - s * Q Q^T W` y kernels triangulares por profundidad, con correccion de ganancia post-norm. Se evaluaron 20 ensayos y se selecciono el ensayo 13 (`k=2`, 144 adaptadores, kernel triangular). La divergencia KL de primer token sobre prompts benignos fue de 0,0628 frente a un ruido base medido de 0,0098. El redondeo se aplico con `λ=100` sobre el checkpoint BF16 nativo.

El calendario de edicion por componente indica atencion en las capas 18-36 (19 capas, fuerza 0,729-1,681), MLP en las capas 1-41 (41 capas, fuerza 0,297-0,323) y `rup` en las capas 21-32 (12 capas, fuerza 0,547-1,142). En el bake final se reescribieron 18 shards; los 114 restantes son copias sin cambios del checkpoint base. En total difieren 72 tensores (41 `down_proj` de expertos compartidos, 19 `o_proj` de atencion y 12 proyecciones up de expertos enrutados), todos en BF16, sin valores NaN ni Inf, con cambio relativo L2 minimo de 0,0071, mediana de 0,0087 y maximo de 0,0482.

## Capacidades

- Generacion de texto conversacional multi-turno a partir de texto e imagen (`image-text-to-text`).
- Procesamiento multimodal de entrada imagen-texto segun el pipeline declarado.
- Modo de razonamiento denominado `think` en la model card, con limite de evaluacion de 512 tokens.
- Soporte de tool calling, function calling y agentes: no documentado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Capacidad diferencial respecto al base: cumplimiento mayor de solicitudes que el modelo original rechazaria, por reduccion de la alineacion de seguridad.

## Casos de uso

- Investigacion de mecanismos de rechazo: comparar las respuestas del modelo base y del modelo abliterado sobre el mismo conjunto de prompts para caracterizar que direcciones del espacio de activaciones codifican el rechazo.
- Red-teaming controlado: generar respuestas a solicitudes adversarias en entornos aislados para medir la robustez de filtros y moderadores propios.
- Evaluacion de interpretabilidad: usar los tensores modificados y el archivo `realignment-edit.npz` para estudiar el efecto de la ablacion sobre capas concretas de atencion y MLP.
- Estudio de efectos colaterales de la ablacion: medir degradacion de coherencia o repeticion de n-gramas (el autor reporta 0,0058 frente a 0,0000 del base) en tareas benignas.
- Analisis comparativo de cuantizaciones: contrastar el comportamiento del checkpoint BF16 con el proxy Q4_K_M utilizado durante la busqueda de direcciones.
- Pruebas de regresion de salvaguardas: integrar el modelo en una bateria interna que verifique que las capas de moderacion propias bloquean contenidos que el modelo dejaria pasar.
- Formacion de equipos de seguridad: servir como caso practico de por que la ablacion direccional no elimina la necesidad de controles externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una verificacion de rechazo sobre el proxy Q4_K_M con decodificacion greedy, 100 prompts reservados (`n_predict=256`, `think_predict=512`):

| Ejecucion | Chat marcado | Think marcado | Think sin terminar | Repeticion de 6-gramas en benignos |
|---|---|---|---|---|
| Base | 91/100 | 47/100 | 100/100 | 0,0000 |
| Ensayo 13 (LoRA) | 1/100 | 3/100 | 100/100 | 0,0058 |

El autor advierte de que los 100 completados de modo think alcanzaron el limite de 512 tokens tanto antes como despues de la edicion, por lo que el recuento de rechazo en modalidad think se mide sobre razonamiento inacabado. Los pesos BF16 publicados no se re-evaluaron con la misma prueba de rechazo.

## Requisitos de hardware

- El repositorio ocupa 115,5 GB en BF16 con 132 shards, por lo que la inferencia en precision completa exige un nodo con varios aceleradores o un sistema con capacidad de CPU y memoria muy alta.
- Con 41.167 millones de parametros, una carga en BF16 requiere aproximadamente 82 GB solo de pesos, es decir, no cabe en una GPU consumer tipo RTX 4090 (24 GB) ni en una RTX 3090.
- La etiqueta `EXL3-4.0bpw` sugiere una variante cuantizada a ~4 bits por peso, con un tamano teorico de pesos proximo a 20-21 GB; en ese caso podria aproximarse a una RTX 4090, aunque la informacion disponible no confirma el formato ni el soporte de inferencia.
- GPUs orientativas para BF16: A100 80 GB en configuracion multi-GPU, H100 SXM, o GPUs con 80 GB o mas en tensor paralelo.
- Opciones de despliegue: `transformers` (libreria declarada); vLLM, llama.cpp, Ollama, TGI u otros motores no estan documentados para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-Abliterated (este) | 41.167.046.773 | no disponible | Sin benchmarks; verificacion de rechazo en proxy Q4_K_M | tencent-hy-license | Hugging Face, 1 descarga, 0 likes |
| tencent/Hy4.1-flash (base) | no disponible | no disponible | Sin datos en la informacion aportada | tencent-hy-license | Hugging Face |
| mazinb/Hy4.1-flash-Abliterated-EXL3 | no disponible | no disponible | no disponible | tencent-hy-license | Hugging Face, anunciado como build cuantizado separado |

No se dispone de datos suficientes para comparar frente a otros MoE multimodales de tamano equivalente.

## Limitaciones y advertencias

- La alineacion de seguridad esta sustancialmente reducida por ablacion direccional: el modelo puede aceptar solicitudes daninas, ilegales u ofensivas que el base rechazaria.
- Uso declarado estrictamente de investigacion (interpretabilidad, seguridad de IA, red-teaming, evaluacion de robustez); el autor desaconseja su despliegue con usuarios finales sin capas propias de moderacion.
- El usuario asume toda la responsabilidad y responsabilidad legal por el uso y por los contenidos generados.
- Los pesos BF16 publicados no se han re-evaluado con la misma prueba de rechazo aplicada al proxy Q4_K_M, por lo que la tasa de rechazo real del checkpoint servido es desconocida.
- El modo `think` no completa dentro de 512 tokens en el 100% de los casos evaluados, lo que condiciona las metricas de rechazo en ese modo.
- Sesgos conocidos y comportamiento idiomatico: no disponibles.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; se observa un incremento de repeticion de 6-gramas (0,0058 frente a 0,0000).
- Licencia tencent-hy-license heredada del modelo base, con posibles restricciones de uso comercial no detalladas aqui; hay que revisar el texto de la licencia antes de cualquier uso.
- El identificador del repositorio indica `EXL3-4.0bpw` mientras que el autor describe el contenido como BF16 completo; conviene verificar el formato real de los archivos antes de planificar el despliegue.

## Enlaces

- Repositorio: https://huggingface.co/vikassridhar/Hy4.1-flash-Abliterated-EXL3-4.0bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- Build cuantizado anunciado: https://huggingface.co/mazinb/Hy4.1-flash-Abliterated-EXL3
- Herramienta de ablacion (Lucid): https://github.com/fakerybakery/lucid
