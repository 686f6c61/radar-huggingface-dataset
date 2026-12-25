# PGRG/Ling-3.0-tiny-KK-Gr-step100

## Resumen

Ling-3.0-tiny-KK-Gr-step100 es un ajuste fino (fine-tuning) del modelo base inclusionAI/Ling-3.0-tiny, publicado por el usuario PGRG en Hugging Face. Se trata de un modelo de generacion de texto y conversacional de aproximadamente 7.893 millones de parametros, entrenado durante 100 pasos especificamente sobre el problema logico "Knights and Knaves" (caballeros y escuderos), un clasico de razonamiento deductivo en el que unos personajes siempre dicen la verdad y otros siempre mienten.

El aspecto tecnico mas destacable es la tecnica de entrenamiento: solo los gradientes de las posiciones de respuesta contribuyen a la actualizacion de Adam (alpha = 0), es decir, se enmascara la loss para que unicamente los tokens generados por el modelo (no los del prompt) produzcan gradiente. Esto es una variante de entrenamiento supervisado sobre respuestas que suele usarse para reforzar habilidades de razonamiento o formato sin alterar la representacion del contexto de entrada.

El modelo es relevante como experimento de reproduccion y estudio de ajuste fino selectivo: parte de un modelo base hibrido (arquitectura "bailing_hybrid" segun los tags del Hub), aplica un entrenamiento muy corto (100 pasos, learning rate 1e-6, semilla 42) y reporta una exactitud in-domain del 90,81% en tres semillas de evaluacion. Su utilidad practica fuera del dominio de entrenamiento es limitada, pero sirve como referencia de como se comporta un ajuste minimo sobre un modelo de 7,9 B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (transformador hibrido, segun tag del Hub); requiere `trust_remote_code=True` |
| Parametros totales | 7.893.392.800 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; 59 tensores conservados en FP32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato sharded en la raiz + `rank_shards/` originales) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base inclusionAI/Ling-3.0-tiny, etiquetada en el Hub como `bailing_hybrid`, lo que indica un diseno hibrido de atencion (en la linea de los modelos Bailing de inclusionAI). No se dispone de detalles publicados en la informacion proporcionada sobre el numero de capas, dimensiones, tipo exacto de capas hibridas ni ventana de contexto. La carga requiere codigo remoto del repositorio base fijado a la revision `9a98e35fe1c9ee255f78dd64771c7ae15a799481`; el repositorio de este ajuste no incluye Python personalizado.

El ajuste fino se realizo sobre el conjunto de datos "Knights and Knaves" durante 100 pasos con learning rate 1e-6 y semilla 42. La innovacion del procedimiento es que solo las posiciones de respuesta contribuyen al update de Adam (alpha = 0): los tokens del prompt quedan fuera de la funcion de perdida. Los pesos resultantes estan pensados para inferencia en BF16, con 59 tensores preservados en FP32, y se distribuyen en cuatro shards con todos los nombres, formas y dtypes originales intactos. El autor incluye digests SHA256 en `checksums.json`. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva y conversacional (pipeline `text-generation`).
- Razonamiento logico deductivo en el dominio especifico de Knights and Knaves, con una exactitud in-domain declarada del 90,81% en tres semillas de evaluacion.
- Capacidad de seguir el formato de pregunta-respuesta visto durante el ajuste.
- No consta soporte de tool calling o function calling.
- No consta soporte de modo agente ni de razonamiento multi-paso fuera del dominio entrenado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Evaluacion de tecnicas de ajuste fino selectivo: el modelo sirve como caso de estudio reproducible (hiperparametros, semilla y revision fijados) para investigar el efecto de enmascarar la loss solo a posiciones de respuesta en modelos de 7,9 B.
- Investigacion academica sobre razonamiento deductivo: permite medir la exactitud en problemas de caballeros y escuderos y comparar contra el base inclusionAI/Ling-3.0-tiny sin ajustar, con el mismo tokenizador y revision.
- Banco de pruebas de carga con codigo remoto: al requerir `trust_remote_code=True` sobre la revision fijada del base, es util para auditar el proceso de carga de pesos sharded con `rank_shards/` y validar digests SHA256 en pipelines internos.
- Generacion de respuestas para puzzles logicos de tipo Knights and Knaves en entornos educativos: el ajuste esta especializado en ese formato y obtiene un 90,81% in-domain, por lo que puede integrarse en demos de logica proposicional.
- Prueba de regresion de infraestructura de inferencia: un checkpoint de 15,8 GB en BF16 con arquitectura hibrida sirve para validar el soporte de vLLM/TGI/Transformers frente a un checkpoint poco comun, aunque dichas herramientas no se citan explicitamente en la informacion disponible.
- Referencia base para nuevos ajustes encadenados: al conservar los nombres, formas y dtypes originales, los shards se pueden reutilizar como punto de partida de experimentos adicionales sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato numerico declarado por el autor es la exactitud in-domain del 90,81% en tres semillas de evaluacion sobre el conjunto Knights and Knaves.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,8 GB solo para pesos (7.893.392.800 parametros x 2 bytes), mas overhead de contexto y activaciones; el repositorio ocupa 15,8 GB en disco.
- En FP16/BF16 cabe en una GPU de 24 GB (por ejemplo, RTX 4090) con margen ajustado para contexto corto; para contextos largos conviene una A100 40GB o H100.
- Cuantizacion a 8 bits o 4 bits permitiria encajar el modelo en GPUs de 16 GB o 8-12 GB, pero el autor no publica versiones cuantizadas ni tipos de cuantizacion soportados.
- Opciones de despliegue: Transformers con `trust_remote_code=True` sobre la revision del base (`9a98e35fe1c9ee255f78dd64771c7ae15a799481`) y carga manual de `rank_shards/*.safetensors`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-KK-Gr-step100 (este) | 7,893 B | no disponible | 90,81% in-domain (Knights and Knaves) | MIT | Hub, requiere codigo remoto del base |
| inclusionAI/Ling-3.0-tiny | no disponible en la informacion | no disponible | no disponible | no disponible | Hub |
| Otros ajustes sobre Ling-3.0-tiny | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El ajuste se ha realizado exclusivamente sobre problemas de Knights and Knaves durante 100 pasos; fuera de ese dominio es previsible una degradacion respecto al modelo base, aunque no se publican evaluaciones generales que lo cuantifiquen.
- Sesgos conocidos: no disponibles; no hay analisis por idioma, genero ni origen.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el campo "exactitud in-domain" no cubre la veracidad fuera de dominio.
- La carga requiere `trust_remote_code=True` sobre la revision fijada del base; hay que auditar el codigo remoto antes de habilitarlo en produccion.
- El repositorio usa cuatro shards en la raiz y `rank_shards/` originales; la carga manual con `strict=True` exige que los nombres y dtypes coincidan con el modelo base.
- Licencia MIT declarada por el autor, pero el modelo derivado hereda las condiciones del base inclusionAI/Ling-3.0-tiny, cuya licencia no se detalla en la informacion disponible; conviene verificar antes de uso comercial.
- El autor indica que los pesos son para inferencia; no se documenta su uso para continuar el entrenamiento.
- No hay informacion sobre idiomas soportados ni longitud de contexto, por lo que no se recomienda su uso en produccion multilingue sin evaluacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PGRG/Ling-3.0-tiny-KK-Gr-step100
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Revision fijada del base: 9a98e35fe1c9ee255f78dd64771c7ae15a799481
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
