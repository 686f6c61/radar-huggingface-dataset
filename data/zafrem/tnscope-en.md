# zafrem/tnscope-en

## Resumen

tnscope-en es un clasificador de texto en inglés desarrollado por zafrem, pensado como una primera etapa (stage 2) dentro del proyecto tnscope de moderación de contenido. Se trata de un ajuste fino de `distilbert/distilroberta-base`, una versión destilada de RoBERTa-base de 82.119.938 parámetros, por lo que es un modelo encoder pequeño y barato de ejecutar.

Su propósito declarado es filtrar texto y marcarlo para revisión humana en lugar de decidir bloqueos automáticos. El autor lo presenta explícitamente como un filtro económico de primera pasada, no como un sistema de decisión final. Detecta señales de discurso de odio y toxicidad, aunque el propio autor advierte que las etiquetas de los datos de entrenamiento son más amplias que el objetivo del proyecto (difamación y odio), por lo que también marca simple blasfemia.

Es relevante por su enfoque pragmático: licencia permisiva CC BY 4.0, pesos publicados en safetensors y ONNX, pipeline de `text-classification`, y disponibilidad para servidores de inferencia con `text-embeddings-inference`. Aun así, el repositorio es muy reciente (creado en diciembre de 2026), acumula pocas descargas (26) y ningún like, y no publica resultados de benchmarks con este modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa destilada, base `distilbert/distilroberta-base`) |
| Parametros totales | 82.119.938 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (limitada por la de distilroberta-base, no se detalla en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible (se publican pesos safetensors y ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors y ONNX |
| Pipeline | `text-classification` |
| Librería | transformers |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de un encoder transformer de tipo RoBERTa destilado (`distilbert/distilroberta-base`), orientado a clasificación de secuencias. No emplea mezcla de expertos ni arquitecturas híbridas: es un modelo denso de 82,1 millones de parámetros que produce una clasificación por secuencia, adecuada para codificar texto corto y decidir si debe marcarse para revisión.

Los datos de entrenamiento provienen de cuatro conjuntos públicos: Davidson et al. 2017 (licencia MIT), Civil Comments (CC0), Measuring Hate Speech (CC BY 4.0) y Dynamically Generated Hate (CC BY 4.0). El autor indica que los conjuntos de test nunca se usaron para entrenamiento ni para elegir hiperparámetros. No se detalla en la información disponible el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; tampoco se describe ninguna innovación técnica destacable más allá del ajuste fino sobre el backbone destilado.

## Capacidades

- Clasificación binaria o multiclase de texto para señales de odio y toxicidad, insuficiencia y contenido problemático en inglés.
- Detección de blasfemia y lenguaje soez, consecuencia de la cobertura de las etiquetas de los datos de entrenamiento.
- Actúa como filtro de primera pasada en pipelines de moderación de contenido, generando una señal de revisión.
- Integración directa con `transformers` y con `text-embeddings-inference`, además de exportación ONNX.
- Uso como `text-classification` compatible con endpoints estándar de despliegue.
- No se documentan capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Moderación de comentarios en foros y plataformas web: el modelo clasifica cada comentario entrante y marca los sospechosos para revisión humana, con bajo coste por petición al ser un encoder de 82 millones de parámetros.
- Filtrado previo en colas de revisión: se usa como primera criba para reducir el volumen que llega a revisores, dejando la decisión final a humanos.
- Clasificación por lotes de grandes volúmenes de texto histórico: su pequeño tamaño permite procesar millones de documentos en una GPU consumer o incluso en CPU.
- Servicios de moderación de bajo consumo: integrable mediante ONNX en entornos con poca memoria o en servidores sin GPU.
- Investigación en detección de toxicidad: base reproducible (licencia CC BY 4.0) para experimentos con conjuntos de datos públicos de hate speech.
- Señal auxiliar en sistemas de anotación: pre-etiquetado automático de datos para acelerar la revisión manual de corpus.
- Endpoint compatible con `text-embeddings-inference` para exponer la clasificación como API HTTP en una infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No results were saved with this model", y advierte que el conjunto `gold_test` es un pequeño conjunto escrito por IA sin revisión de hablantes nativos.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada, pero por el tamaño (82,1 millones de parámetros) el modelo cabe holgadamente en menos de 1 GB en precisión completa y menos de 0,5 GB en formatos ONNX optimizados.
- GPU recomendadas: una GPU consumer actual (por ejemplo, RTX 3060 o RTX 4090) puede ejecutar inferencia de forma sobrada; también GPU de centro de datos (A100, H100) si se busca alto throughput agregado.
- Cabe en GPU consumer: sí, con margen amplio, incluso en modelos con 4-8 GB de VRAM.
- Cabe en CPU: probablemente sí, dado el tamaño del modelo, aunque no se proporcionan cifras de latencia.
- Opciones de despliegue: `transformers`, exportación ONNX, `text-embeddings-inference`, y despliegue estándar perfilado como `text-classification` compatible con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de comparativas oficiales ni de resultados de benchmarks. Como alternativas de la misma categoría pueden citarse los clasificadores de toxicidad basados en encoders como la familia de modelos de `unitary/toxic-bert` o `facebook/roberta-hate-speech-dynabench-r4-target`, que comparten arquitectura encoder y tarea. Sin embargo, al no haber números de rendimiento publicados en la información disponible, no es posible establecer comparaciones cuantitativas fiables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tnscope-en | 82.119.938 | No disponible | CC BY 4.0 | Hugging Face (26 descargas) |
| Alternativas de la misma tarea | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Las etiquetas de los datos de entrenamiento son más amplias que el objetivo del proyecto (difamación y odio), por lo que el modelo también marca simple blasfemia.
- El autor indica que comete errores en ambas direcciones, especialmente en textos cortos o ambiguos.
- Los resultados provienen de una única ejecución y no se han guardado métricas oficiales.
- No debe usarse como única base para tomar acciones contra una persona.
- Solo cubre inglés; no hay soporte multilingüe declarado.
- No se proporcionan tan vezos detallados ni límites de contexto exactos.
- Licencia CC BY 4.0: permite uso comercial y adaptación con atribución; es necesario cumplir las condiciones de atribución.
- Uso previsto como filtro de primera pasada con revisión humana, no como sistema de decisión final.
- El repositorio tiene pocas descargas y ningún like, lo que limita la validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zafrem/tnscope-en
- Repositorio del proyecto tnscope: https://github.com/zafrem/tnscope
- Modelo base: https://huggingface.co/distilbert/distilroberta-base
