# yerramsettysuchita/pramaan-qwen3.5-4b-eu-cosmetics

## Resumen

Pramaan es un conjunto de adaptadores LoRA publicados por el usuario yerramsettysuchita sobre el modelo base Qwen/Qwen3.5-4B, orientados a una tarea muy concreta: comprobar listas de ingredientes cosméticos frente a la normativa europea (Reglamento (CE) n.º 1223/2009) y emitir un veredicto en JSON. El proyecto no entrena un modelo desde cero, sino que especializa un modelo pequeño de 4.000 millones de parámetros mediante PEFT y lo acompaña de un verificador de reglas construido a partir del texto legal (2.385 reglas derivadas de los anexos de la UE). El repositorio ocupa 0,3 GB y contiene los pesos del adaptador en formato safetensors.

La relevancia práctica del proyecto está en su enfoque de "prueba respaldada": en lugar de confiar en la fluidez del modelo, cada afirmación de la respuesta se contrasta con el verificador de reglas, que la clasifica como confirmada, pendiente de revisión o rechazada. Sobre un conjunto de test de 2.000 elementos, el adaptador E5 (con filas de reglas en el prompt) alcanza un 24,8 % de respuestas exactas y un 76,8 % de F1 en la detección de flags, con solo un 0,6 % de ingredientes alucinados.

El modelo está pensado para un nicho regulatorio y lingüístico: cubre inglés, francés, hindi y telugu, y su licencia Apache 2.0 permite uso comercial. Su utilidad real es como componente de un pipeline de cumplimiento normativo asistido, no como sustituto de la revisión legal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con adaptadores LoRA (PEFT) sobre Qwen/Qwen3.5-4B |
| Parámetros totales | No disponible (el adaptador ocupa 0,3 GB; el base Qwen3.5-4B tiene 4B) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés, francés, hindi y telugu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo no es un modelo nuevo, sino un adaptador LoRA acoplado a Qwen/Qwen3.5-4B mediante la librería `peft`. La innovación del proyecto no está en la arquitectura del transformer, sino en el método de construcción de los datos de entrenamiento: parte del Reglamento (CE) n.º 1223/2009, lo convierte en una tabla de 2.385 reglas y genera un verificador que certifica filas de datos extraídas de etiquetas de Open Beauty Facts (procesados con Adaption Adaptive Data). Solo las filas certificadas por el verificador se usan para entrenar los adaptadores, y el mismo verificador puntúa las salidas del modelo en inferencia.

Se publican varias variantes entrenadas (E1 a E5) más dos brazos de referencia no entrenados (E0, modelo base, y E0-3shot). La variante E3 usa filas certificadas, E4 añade versiones en inglés, francés, hindi y telugu, y E5 introduce filas de reglas oráculo directamente en el prompt. No hay información disponible sobre el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO; el proyecto no menciona ninguna de estas técnicas.

## Capacidades

- Generación de veredictos de cumplimiento normativo en formato JSON sobre listas de ingredientes cosméticos.
- Aplicación de reglas derivadas de los anexos del Reglamento (CE) n.º 1223/2009 de la UE.
- Explicación de flags y citas de identificadores de regla con los que el verificador puede contrastar cada afirmación.
- Capacidad multilingüe en inglés, francés, hindi y telugu (variante E4).
- Integración con un verificador externo en Python que clasifica cada claim en confirmado, pendiente de revisión o rechazado.
- No se ha documentado soporte de tool calling, function calling ni modos de razonamiento especiales.

## Casos de uso

- Revisión previa de etiquetado de productos cosméticos: el adaptador E4 recibe una lista INCI y devuelve un JSON con ingredientes prohibidos o restringidos, cantidades máximas y texto obligatorio de etiqueta, con las reglas citadas para que un verificador las contraste antes de publicación.
- Integración en el flujo de formulación de un fabricante: antes de fijar la fórmula, el pipeline consulta el adaptador y presenta una lista de incidencias con su referencia normativa, reduciendo el trabajo manual del equipo de asuntos regulatorios.
- Auditoría de catálogos históricos de minoristas: E4 permite lotes de revisión en inglés y francés, con salidas en JSON parseables (96,5 % de tasa de parseo) aptas para volcado a una base de datos.
- Asistencia multilingüe en mercados de India: los idiomas hindi y telugu cubren la comunicación con proveedores y equipos locales, manteniendo el mismo esquema de veredictos que el pipeline central.
- Pre-filtrado en herramientas de cumplimiento para marketplaces: el modelo genera candidatos de infracción que el verificador de reglas filtra antes de escalar a un revisor humano, lo que reduce falsos positivos en la revisión.
- Documentación técnica asistida: a partir del JSON de veredicto, se generan borradores de fichas de producto con textos de advertencia obligatorios y justificación normativa, siempre que las afirmaciones hayan pasado el verificador.
- Formación interna en equipos regulatorios: el modelo permite experimentar con casos de prueba en un entorno local de 4B, sin necesidad de infraestructura cloud, gracias a la licencia Apache 2.0.

## Benchmarks y rendimiento

Los datos declarados por el autor corresponden al conjunto de test `pramaan-test_v1` (2.000 elementos, evaluado una sola vez) y a tres variantes del adaptador. Ninguno de los resultados está marcado como verificado.

| Modelo | Exact answer (%) | Flag F1 (%) | Rule-ID consistency (%) | Hallucinated ingredients (%) | Parse rate (%) | Cited exact (%) |
|---|---:|---:|---:|---:|---:|---:|
| Base Qwen3.5-4B (E0) | 3,2 | No disponible | No disponible | No disponible | No disponible | No disponible |
| Pramaan E3 (filas certificadas) | 10,4 | 55,2 | 30,4 | 1,5 | 96,1 | 0,9 |
| Pramaan E4 (filas certificadas en 4 idiomas) | 15,5 | 63,3 | 40,8 | 1,4 | 96,5 | 1,7 |
| Pramaan E5 (filas oráculo en prompt) | 24,8 | 76,8 | 99,9 | 0,6 | 100,0 | 24,6 |

La model card menciona además una mejora de 11,3 % a 24,8 % en respuestas exactas entre E1 y E5, y señala que la mayoría de respuestas siguen sin ser exactas, por lo que el verificador y el texto legal deben consultarse antes de fiarse de una respuesta individual.

## Requisitos de hardware

- Inferencia con el modelo base Qwen3.5-4B y el adaptador LoRA: la VRAM depende de la cuantización elegida, que no está documentada en la ficha; un modelo de 4B en FP16 ronda los 8-9 GB y en 4 bits puede situarse en el entorno de 3-4 GB.
- GPUs recomendadas: no hay recomendaciones explícitas del autor; por tamaño, una RTX 4090, RTX 3090 o A100 son compatibles, y una GPU consumer con 8 GB o más puede ejecutar el modelo si se cuantiza.
- Despliegue: no se especifican opciones de servicio; al ser un adaptador PEFT sobre Qwen3.5-4B, encaja en stacks de vLLM, TGI o `transformers`, y el modelo base puede servirse con llama.cpp u Ollama si se dispone de una cuantización GGUF del base.
- Latencia y throughput: no disponibles.
- El verificador de reglas y la parte de parsing JSON se ejecutan en Python y no requieren GPU.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pramaan (LoRA sobre Qwen3.5-4B) | 4B + adaptador | No disponible | Cumplimiento cosmético UE, 4 idiomas | Apache 2.0 | Hugging Face |
| Qwen3.5-4B base | 4B | No disponible | Uso general | Apache 2.0 | Hugging Face |
| Qwen2.5-3B / Qwen3-4B (familia) | 3B-4B | No disponible | Uso general | Apache 2.0 | Hugging Face |
| Mistral 7B Instruct | 7B | No disponible | Uso general | Apache 2.0 | Hugging Face |

No hay datos públicos comparativos de otros modelos en la misma tarea (cumplimiento cosmético UE), por lo que la comparativa se limita a modelos de tamaño y licencia similares. El único punto de comparación directo documentado es el propio base Qwen3.5-4B sin adaptar, con 3,2 % de exactitud frente al 24,8 % de la variante E5.

## Limitaciones y advertencias

- El alcance es exclusivamente informativo cosmético regulatorio: no constituye asesoramiento médico, legal ni de seguridad.
- Cubre solamente los anexos de la UE; no contempla regulaciones de otros mercados.
- La exactitud de E5 es del 24,8 %, por lo que la mayoría de respuestas no son exactas; es obligatorio pasar cada afirmación por el verificador antes de usarla.
- Los benchmarks declarados no están verificados (`verified: false`) y corresponden a un único conjunto de test de 2.000 elementos.
- Riesgo de alucinación de ingredientes documentado entre 0,6 % y 1,5 % según variante.
- No hay información sobre sesgos conocidos, longitud de contexto efectiva ni comportamiento fuera de dominio.
- La variante E5 depende de que el prompt incluya filas oráculo, lo que puede no replicarse en producción sin un sistema que recupere esas filas.
- El modelo no ha sido probado por terceros según los datos disponibles.
- La licencia Apache 2.0 cubre el adaptador publicado; el uso debe cumplir también las condiciones del modelo base Qwen3.5-4B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yerramsettysuchita/pramaan-qwen3.5-4b-eu-cosmetics
- Dataset certificado: https://huggingface.co/datasets/yerramsettysuchita/pramaan-certified-inci
- Notebook de resultados: https://www.kaggle.com/code/suchitayerramsetty/pramaan-results
- Demo en Kaggle: https://www.kaggle.com/code/suchitayerramsetty/pramaan-try-v1
- Repositorio GitHub: https://github.com/yerramsettysuchita/Pramaan
- Dataset de reglas en Kaggle: https://www.kaggle.com/datasets/suchitayerramsetty/pramaan-eu-cosmetic-rules
