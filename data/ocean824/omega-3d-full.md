# ocean824/omega-3d-full

## Resumen

omega-3d-full es un ajuste fino completo (full-weight fine-tune, sin LoRA y con todos los tensores descongelados) del modelo de generacion de formas 3D `slat_flow_img2shape_dit_1_3B_512_bf16`, que forma parte de la familia TRELLIS.2 de Microsoft. Lo publica el usuario ocean824 en Hugging Face y esta especializado en la tarea image-to-3D: dado un objeto representado en una imagen, predice la forma 3D correspondiente en el espacio latente de 512 tokens (latentes SLAT) que emplea TRELLIS.2.

El entrenamiento se realizo sobre el dataset `ocean824/omega-3d-triposr-meshes-trellis2`, compuesto por 948 objetos con mallas generadas mediante TripoSR y convertidas a latentes de 512. Se trata de un experimento de ajuste con 3000 pasos, micro-batch 4x4 y optimizador AdamW con tasa de aprendizaje 1e-05 (cosine), que entrena 1.292B parametros repartidos en 640 tensores.

Su relevancia es limitada pero concreta: demuestra un flujo de trabajo reproducible de fine-tuning completo sobre el DiT de flujo de formas de TRELLIS.2, util para quien quiera adaptar el modelo base a un dominio especifico de objetos 3D. No obstante, la model card no documenta una evaluacion de calidad ni una mejora demostrada frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de flujo de formas, componente `slat_flow_img2shape_dit_1_3B_512_bf16` de TRELLIS.2 |
| Parametros totales | 1.292B entrenados (640 tensores); el modelo base TRELLIS.2-4B declara 4B en su nombre |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de generacion 3D, no de texto) |
| Tipos de cuantizacion | no disponible; pesos publicados en bf16 |
| Idiomas soportados | no disponible (entrada image-to-3D, no textual) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`slat_flow_img2shape_dit_1_3B_512_bf16.safetensors`) + JSON de configuracion |

## Arquitectura y entrenamiento

El modelo es un ajuste completo del DiT de flujo de formas de TRELLIS.2, que opera sobre latentes SLAT de 512 tokens. Se descongelaron todos los tensores (640) y se entrenaron 1.292.253.728 parametros, sin LoRA ni adaptadores. El entrenamiento duro 4,97 horas con 3000 pasos, micro-batch de 4 x 4 y AdamW con tasa de aprendizaje 1e-05 y planificacion cosine.

El dataset de entrenamiento contiene 948 objetos con mallas generadas por TripoSR, convertidas a latentes de 512. La perdida registrada paso de 0,5982 a 0,7176 durante el entrenamiento; la model card no explica ni comenta este aumento, por lo que no es posible interpretarlo como mejora o degradacion sin evaluacion adicional. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de formas 3D a partir de una imagen (image-to-3D) en el espacio latente de TRELLIS.2.
- Prediccion de latentes SLAT de 512 tokens compatibles con el pipeline de TRELLIS.2.
- Integracion como checkpoint de shape-flow dentro de TRELLIS.2 mediante `trellis2.models.from_pretrained`.
- No se documentan capacidades de texto, codigo, matematicas, vision general, tool calling, agentes ni modo de razonamiento.
- No se documentan capacidades multilingues (la entrada es una imagen, no texto).

## Casos de uso

- Reconstruccion de mallas 3D desde imagenes de producto: el modelo predice la forma 3D de un objeto a partir de una imagen, adecuado para catalogos de e-commerce donde se necesita un modelo 3D aproximado a partir de una foto.
- Prototipado rapido en diseno industrial: generar formas 3D preliminares de piezas a partir de bocetos o renders antes de pasar a modelado CAD.
- Generacion de activos para videojuegos y escenas virtuales: producir mallas base de objetos cotidianos (muebles, utensilios) a partir de imagenes de referencia para poblar escenas.
- Aumento de datos 3D: usar el modelo para generar variaciones de formas 3D que alimenten pipelines de entrenamiento de otros modelos de vision o de reconstruccion.
- Investigacion en fine-tuning de modelos 3D: el checkpoint sirve como ejemplo reproducible de ajuste completo de un DiT de flujo de formas sobre un dataset propio de 948 objetos.
- Evaluacion comparativa de pipelines TripoSR + TRELLIS.2: permite probar como afecta un ajuste especifico al modelo base en la reconstruccion de objetos del dominio de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia, el checkpoint pesa 2,6 GB en bf16 (1,292B parametros), por lo que la inferencia en bf16 requiere aproximadamente 3-4 GB solo para pesos, mas el resto del pipeline TRELLIS.2 (codificadores de imagen, decodificador de latentes y renderizado).
- GPU recomendadas: no disponible. Por tamano de pesos, el componente shape-flow cabe en GPUs consumer con 8-12 GB de VRAM, pero el pipeline completo de TRELLIS.2 puede requerir mas memoria.
- Cabe en GPU consumer: probablemente si para el checkpoint aislado; no confirmado para el pipeline completo.
- Opciones de despliegue: carga mediante `trellis2.models.from_pretrained` sobre una carpeta local con el `.safetensors` y el `.json`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de generacion 3D).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| omega-3d-full | 1.292B entrenados (base TRELLIS.2-4B) | no disponible | image-to-3D | no disponible | Hugging Face (0 descargas) |
| microsoft/TRELLIS.2-4B | 4B (segun nombre) | no disponible | image-to-3D | no disponible | Hugging Face (modelo base) |
| TripoSR | no disponible | no disponible | image-to-3D | no disponible | usado para generar el dataset |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No se ha publicado ninguna evaluacion cuantitativa ni cualitativa del checkpoint; no hay evidencia de que mejore al modelo base.
- La perdida de entrenamiento aumento de 0,5982 a 0,7176, lo que puede indicar sobreajuste o inestabilidad; la model card no lo analiza.
- El dataset de entrenamiento es pequeno (948 objetos) y generado sinteticamente con TripoSR, por lo que el dominio cubierto es limitado y puede sesgar las formas generadas hacia ese tipo de mallas.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial; ademas, hereda las condiciones del modelo base microsoft/TRELLIS.2-4B, que tampoco se detallan aqui.
- No se documentan sesgos, idiomas ni limitaciones de contexto porque el modelo no procesa texto.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026; es un experimento sin validacion externa.
- No se documenta compatibilidad con cuantizaciones ni con frameworks de despliegue estandar; solo se indica la carga mediante la libreria trellis2.

## Enlaces

- Hugging Face: https://huggingface.co/ocean824/omega-3d-full
- Modelo base: https://huggingface.co/microsoft/TRELLIS.2-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/ocean824/omega-3d-triposr-meshes-trellis2
