# tensorkelechi/sketch-paintbrush-lora-v1

## Resumen

Sketch Paintbrush Blueprint-Conditioned Control-LoRA v1 es un adaptador LoRA de rango 32 desarrollado por tensorkelechi que se aplica sobre el modelo de difusion `Qwen/Qwen-Image-2.1`. Su funcion es condicionar la generacion de imagenes a partir de dos entradas simultaneas: un boceto estructural (blueprint) y una imagen de referencia de estilo, de modo que el modelo produzca una pintura acabada que respete la composicion del boceto y adopte el estilo artistico de la referencia.

El adaptador se entrena sobre una base DiT en la que se ha fusionado previamente el adaptador de estilo Chameleon v5 (`tensorkelechi/qwen-image-2.1-styleref-lora`, paso 800), lo que permite aprovechar la capacidad nativa de Qwen-Image-2.1 para manejar multiples imagenes en ranuras separadas. El entrenamiento se realizo con 457 tripletas alineadas de Paintbrush, 400 pasos, batch efectivo de 4 y tasa de aprendizaje de 0,0001.

Es relevante porque ejemplifica un flujo de trabajo de personalizacion controlada sobre modelos de difusion de ultima generacion: en lugar de reentrenar el modelo base, se combinan adaptadores LoRA encadenados para resolver una tarea concreta (transferencia de estilo condicionada por estructura) con un coste de entrenamiento muy reducido. El repositorio ocupa 0,2 GB y el unico artefacto publicado es el fichero de pesos del adaptador en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 32 sobre DiT (Qwen-Image-2.1) con adaptador de estilo Chameleon v5 fusionado en la base |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (claves `lora_A` / `lora_B` compatibles con diffusers/peft) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 que se acopla a la arquitectura DiT (Diffusion Transformer) de Qwen-Image-2.1. La base sobre la que se entrena incorpora el adaptador Chameleon v5 (`tensorkelechi/qwen-image-2.1-styleref-lora`, checkpoint del paso 800) ya fusionado, de forma que el modelo hereda la capacidad de referencia de estilo y el LoRA nuevo aprende la tarea especifica de restilizar un boceto.

El condicionamiento utiliza las dos ranuras nativas de imagen multiple de Qwen-Image-2.1: la primera imagen corresponde al boceto estructural y la segunda a la pintura de referencia de estilo. Durante el entrenamiento, el boceto se presenta en dos variantes: un 50 % como boceto limpio y otro 50 % como boceto degradado (coarsened, con jitter y desaturado), lo que busca robustez frente a bocetos imperfectos. El muestreo se realiza desde ruido puro (sigma = 1,0) en 20 pasos con CFG 2,0 a 768 px. El conjunto de entrenamiento son 457 tripletas alineadas de Paintbrush, con 400 pasos, batch efectivo de 4 y tasa de aprendizaje de 0,0001; la perdida paso de 0,22487 a 0,23366. El prefijo de prompt utilizado es `qwen_styleref_transfer, Use image 2 as the exact style reference. Restyle image 1 (the blueprint) into a finished painting in the exact artistic style of image 2 while preserving the layout, composition and subjects of image 1.`

## Capacidades

- Generacion de imagenes condicionada por dos entradas: boceto estructural (imagen 1) y referencia de estilo (imagen 2).
- Transferencia de estilo preservando composicion, layout y sujetos del boceto.
- Robustez parcial ante bocetos degradados o imprecisos gracias al entrenamiento mixto con bocetos limpios y coarsened/jittered/desaturados.
- Integracion con el ecosistema diffusers/peft mediante claves `lora_A` / `lora_B`.
- Muestreo rapido: 20 pasos con CFG 2,0 a 768 px.
- No se documentan capacidades de generacion de texto, codigo, tool calling, agentes, vision analitica ni audio.

## Casos de uso

- Conceptualizacion de arte: a partir de un boceto rapido y una obra de referencia, generar una pintura acabada que mantenga la composicion del boceto y el estilo de la referencia, util en fases de preproduccion.
- Ilustracion editorial: convertir bocetos de layout en ilustraciones finales con el estilo visual de una serie ya existente, manteniendo coherencia entre entregas.
- Diseno de personajes: fijar la pose y la estructura mediante un boceto y trasladar el acabado pictorico de un artista de referencia para explorar variantes.
- Prototipado de direccion de arte: generar rapidamente multiples propuestas de estilo sobre el mismo boceto para comparar direcciones artisticas antes de producir.
- Restauracion estilistica de bocetos: transformar bocetos degradados o escaneados de baja calidad en pinturas acabadas, aprovechando el entrenamiento con bocetos coarsened y desaturados.
- Educacion artistica: mostrar a estudiantes como un mismo boceto se resuelve en distintos estilos pictoricos cambiando unicamente la imagen de referencia.
- Pipeline de produccion creativa: integrar el adaptador en flujos con diffusers/peft para generar variaciones por lotes a 768 px con 20 pasos y CFG 2,0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la evolucion de la perdida de entrenamiento, de 0,22487 a 0,23366 en 400 pasos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base Qwen-Image-2.1 y del adaptador Chameleon v5 fusionado, no solo del LoRA de 0,2 GB.
- GPU recomendadas: no disponible. Al ser un adaptador sobre un DiT de generacion de imagenes, se espera que requiera GPUs con VRAM suficiente para el modelo base, pero no se especifica.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: diffusers/peft (formato nativo de los pesos); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a un LoRA de difusion.
- Latencia y throughput estimados: no disponible; el muestreo documentado es de 20 pasos a 768 px con CFG 2,0.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sketch Paintbrush LoRA v1 | LoRA rango 32 sobre Qwen-Image-2.1 | no disponible | no disponible | sin benchmarks publicados | no disponible | Hugging Face (0 descargas, 0 likes) |
| Chameleon v5 (`tensorkelechi/qwen-image-2.1-styleref-lora`) | LoRA de referencia de estilo sobre Qwen-Image-2.1 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Qwen-Image-2.1 | Modelo base DiT de generacion de imagenes | no disponible | no disponible | no disponible | no disponible | Hugging Face (`Qwen/Qwen-Image-2.1`) |

No se dispone de datos suficientes para comparar parametros, contexto o rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- El adaptador no es autonomo: requiere fusionar Chameleon v5 en Qwen-Image-2.1 y despues adjuntar este LoRA; usarlo aislado sobre la base no reproduce el comportamiento documentado.
- El entrenamiento se realizo con solo 457 tripletas y 400 pasos, lo que limita la generalizacion a estilos y bocetos muy alejados de los datos de Paintbrush.
- La perdida de entrenamiento aumento ligeramente (de 0,22487 a 0,23366), lo que puede indicar sobreajuste o inestabilidad en el tramo final.
- El prefijo de prompt es parte del contrato de uso: omitirlo o modificarlo puede degradar el resultado.
- No se especifica licencia, lo que impide confirmar si el uso comercial esta permitido; conviene verificar tambien la licencia del modelo base Qwen-Image-2.1 y del adaptador Chameleon v5.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinacion especificos; al ser un modelo de difusion, el riesgo principal es la generacion de contenido visual no fiel al boceto o a la referencia.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de validacion ni de estabilidad en produccion.
- No se publican benchmarks ni evaluaciones cuantitativas de fidelidad estructural o de estilo.

## Enlaces

- Hugging Face: https://huggingface.co/tensorkelechi/sketch-paintbrush-lora-v1
- Adaptador de referencia de estilo Chameleon v5: https://huggingface.co/tensorkelechi/qwen-image-2.1-styleref-lora
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
