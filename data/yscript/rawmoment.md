# yscript/RawMoment

## Resumen

RawMoment es un conjunto de adaptadores y modulos de condicionamiento para el modelo de difusion de imagenes Qwen-Image-2.1, desarrollado por yscript (Sicheng Yang y colaboradores) y presentado en el paper "RawMoment: Recovering the Sharp Moment via Generative RAW-to-RGB Deblurring" (arXiv:2611.35700). El modelo aborda el problema de la desmezcla de movimiento (motion deblurring) directamente en el dominio RAW: en lugar de partir de una imagen RGB ya procesada y degradada, aprovecha los datos lineales del sensor para reconstruir una imagen RGB nitida mediante generacion latente.

Tecnicamente, RawMoment no es un modelo autonomo, sino un conjunto de pesos complementarios (checkpoints) que se acoplan a la columna vertebral congelada de Qwen-Image-2.1. Consta de dos etapas: un VAE de etapa 1 que adapta un codificador RAW al espacio latente RGB preentrenado, y un DiT de etapa 2 que incorpora un LoRA de atencion y modulos de condicionamiento fisico y espectral. Se ofrecen pares de checkpoints entrenados a 512x512 y 1024x1024, todos con 100.000 pasos de entrenamiento y almacenados en FP32.

La relevancia actual radica en que propone un puente generativo entre la captura RAW y la salida RGB nitida, un enfoque poco explorado frente a los pipelines clasicos de deblurring en RGB. Al reutilizar un modelo base de gran calidad como Qwen-Image-2.1, reduce el coste de entrenamiento y hereda parte de su capacidad generativa, lo que lo hace interesante para investigacion en fotografia computacional y restauracion de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador RAW + LoRA sobre DiT de Qwen-Image-2.1 (difusion latente, image-to-image) |
| Parametros totales | no disponible (depende del backbone Qwen-Image-2.1 congelado) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible; checkpoints en FP32 |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (stage1-vae y stage2-dit) |

## Arquitectura y entrenamiento

RawMoment sigue un diseno en dos etapas sobre la base congelada de Qwen-Image-2.1. La etapa 1 (stage1-vae) entrena un codificador RAW y una convolucion de cuantizacion para alinear las senales del sensor con el espacio latente RGB del VAE compartido del modelo base. La etapa 2 (stage2-dit) anade un LoRA de atencion y modulos de condicionamiento espacial y fisico del sensor sobre el DiT, de modo que la generacion queda guiada tanto por la escena como por las caracteristicas fisicas de la captura. El backbone y el VAE RGB compartido permanecen congelados y se cargan desde Qwen-Image-2.1.

Se publican cuatro checkpoints (stage1-vae y stage2-dit para 512x512 y para 1024x1024), todos procedentes de 100.000 pasos de entrenamiento y almacenados en FP32. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; se remite al paper y al repositorio de codigo para esos detalles. La innovacion principal es el planteamiento RAW-to-RGB generativo con condicionamiento fisico, en lugar del deblurring clasico sobre RGB.

## Capacidades

- Reconstruccion RAW-to-RGB: convierte capturas RAW con desenfoque de movimiento en imagenes RGB nitidas.
- Motion deblurring generativo: restaura el "momento nitido" a partir de una exposicion borrosa.
- Image-to-image: pipeline declarado como image-to-image, con pares de checkpoints a 512x512 y 1024x1024.
- Condicionamiento fisico y espectral: integra informacion del sensor y de la escena mediante modulos dedicados.
- Adaptacion de dominio RAW: el codificador de etapa 1 mapea senales RAW al espacio latente RGB preentrenado.
- No se declaran capacidades de texto, tool calling, agentes, vision general, audio ni modo de razonamiento.

## Casos de uso

- Fotografia computacional en movil: integrar el par stage1-vae/stage2-dit en el pipeline de camara para recuperar escenas con movimiento a partir del RAW antes del revelado, aprovechando la informacion lineal del sensor.
- Restauracion de archivos RAW historicos o de baja calidad: procesar capturas borrosas conservadas en RAW para obtener versiones RGB nitidas sin depender de un deblurring RGB previo.
- Investigacion en deblurring: usar los checkpoints como referencia reproducible del metodo descrito en arXiv:2611.35700 para comparar enfoques RAW-to-RGB frente a RGB-to-RGB.
- Preprocesado para vision por computador: generar imagenes nitidas a 1024x1024 como entrada para pipelines de deteccion o segmentacion en escenarios con movimiento.
- Prototipado en estudio fotografico: aplicar el modelo a rafagas con sujetos en movimiento para seleccionar el "momento nitido" reconstruido, con resolucion de 512 o 1024.
- Docencia y divulgacion: demostrar el uso de modelos de difusion preentrenados (Qwen-Image-2.1) adaptados a dominios especificos mediante LoRA y modulos de condicionamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 3,1 GB en FP32 para los cuatro checkpoints, pero la inferencia requiere ademas cargar el backbone y el VAE de Qwen-Image-2.1, cuyo consumo no se detalla.
- GPU recomendadas: no disponible; por el uso de un DiT de Qwen-Image-2.1 en FP32, se preve necesario hardware de gama alta (A100/H100) para ejecucion comoda, aunque no se confirma en la informacion.
- Compatibilidad con GPU de consumo: no confirmada; probablemente limitada por el backbone congelado y la precision FP32.
- Opciones de despliegue: inferencia mediante el repositorio de codigo (github.com/script-Yang/rawmoment); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a texto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RawMoment | Adaptador RAW-to-RGB sobre Qwen-Image-2.1 | no disponible | 512x512 y 1024x1024 | Apache 2.0 | Hugging Face (yscript/RawMoment) |
| Qwen-Image-2.1 | Modelo base de difusion image-to-image | no disponible | no disponible | no disponible en la informacion | Hugging Face (Qwen/Qwen-Image-2.1) |
| Alternativas de deblurring RGB | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables de deblurring RAW-to-RGB en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere el backbone y el VAE de Qwen-Image-2.1: no es un modelo autonomo y depende de la disponibilidad y licencia de ese modelo base.
- Los checkpoints deben emparejarse por resolucion (stage1-vae y stage2-dit del mismo tamano); mezclar resoluciones no esta soportado segun la model card.
- Entrenado unicamente a 512x512 y 1024x1024; el comportamiento fuera de esas resoluciones no esta documentado.
- Almacenado en FP32, lo que incrementa los requisitos de memoria frente a versiones cuantizadas (no se ofrecen cuantizaciones).
- Sin datos publicados de sesgos, tasas de alucinacion ni evaluacion cuantitativa en la informacion disponible.
- Uso comercial permitido por la licencia Apache 2.0, pero conviene verificar las condiciones del modelo base Qwen-Image-2.1.
- Modelo de investigacion con 0 descargas en el momento de la consulta; madurez y soporte limitados.
- No se declaran capacidades multilingues ni de texto; su ambito es exclusivamente la imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yscript/RawMoment
- Paper (arXiv): https://arxiv.org/abs/2611.35700
- PDF del paper: https://arxiv.org/pdf/2611.35700
- Codigo: https://github.com/script-Yang/rawmoment
- Dataset: https://huggingface.co/datasets/yscript/RawMoment
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
