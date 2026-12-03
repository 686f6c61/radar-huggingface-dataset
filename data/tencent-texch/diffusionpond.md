# Tencent-TEXCH/DiffusionPOND

## Resumen

DiffusionPOND es un conjunto de adaptadores LoRA publicados por Tencent (equipo TEXCH) junto a la Universidad de Zhejiang, SII, Westlake University y MBZUAI, que implementan el método descrito en el artículo "DiffusionPOND: Scalable and Online Reinforcement Learning for Few-step Diffusion Models". No es un modelo generativo completo, sino un conjunto de pesos PEFT que se montan sobre modelos base de difusión ya existentes (Stable Diffusion 3.5 Medium y Wan 2.1) para mejorar su calidad en regimen de pocos pasos (NFE = 4).

El marco propone un ajuste por refuerzo en linea, sin profesor, de tipo caja negra: en lugar de depender de modelos de recompensa diferenciables o de anclajes a un modelo docente preentrenado, clasifica las muestras generadas en linea en distribuciones positiva y negativa y optimiza el generador con un unico objetivo de ajuste de distribuciones (Positive-Negative Distribution Matching). Esto permite entrenar generadores de difusion y de flow matching de pocos pasos de forma escalable.

La relevancia actual reside en que reduce el coste de aplicar RL a modelos de difusion rápidos: los adaptadores son pequenos (75,2 MB para SD3.5-M, 188,8 MB para Wan 1.3B y 838,9 MB para Wan 14B), se distribuyen en formato PEFT LoRA estandar y cubren tanto generacion de imagen (text-to-image) como de video (text-to-video).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre transformers de difusion con flow matching; método de RL en linea Positive-Negative Distribution Matching |
| Parametros totales | No disponible como modelo unico; el repositorio contiene 5 adaptadores LoRA independientes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusion; no hay ventana de contexto textual) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; los ejemplos de uso emplean BF16 y FP32 |
| Idiomas soportados | No disponible (prompts de texto; el modelo base SD3.5 y Wan determinan el soporte linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA: `adapter_model.safetensors` + `adapter_config.json`) |

Detalle de los checkpoints publicados:

| Subdirectorio | Base | Pasos | Spec LoRA | Tamano |
|---|---|---|---:|---:|
| `sd35m-geneval-5000-ema` | SD3.5-M + Turbo 4 pasos | 5.000 (EMA) | r=32, alpha=64 | 75,2 MB |
| `sd35m-ocr-5000-ema` | SD3.5-M + Turbo 4 pasos | 5.000 (EMA) | r=32, alpha=64 | 75,2 MB |
| `sd35m-pickscore-5000-ema` | SD3.5-M + Turbo 4 pasos | 5.000 (EMA) | r=32, alpha=64 | 75,2 MB |
| `sd35m-multireward-5000-ema` | SD3.5-M + Turbo 4 pasos | 5.000 (EMA) | r=32, alpha=64 | 75,2 MB |
| `wan21-1.3b-rcm-1000-online` | Wan2.1-T2V-1.3B-rCM (4 pasos) | 1.000 (online) | r=64, alpha=64 | 188,8 MB |
| `wan21-14b-rcm-700-online` | Wan2.1-T2V-14B-rCM (4 pasos) | 700 (online) | r=64, alpha=64 | 838,9 MB |

## Arquitectura y entrenamiento

DiffusionPOND no introduce una arquitectura nueva de red: los pesos liberados son adaptadores LoRA de rango bajo que se insertan en el transformer del modelo base. En el caso de imagen, el adaptador se monta sobre `stabilityai/stable-diffusion-3.5-medium` con el LoRA Turbo de 4 pasos de TensorArt fusionado previamente en FP32 en el transformer y convertido despues a BF16. En video, los adaptadores se aplican sobre los modelos Wan 2.1 T2V en variantes de 1.3B y 14B con destilacion rCM de 4 pasos.

El entrenamiento es el nucleo del metodo: un esquema de RL en linea sin profesor y sin modelo de recompensa diferenciable. En cada iteracion se generan rollouts con el generador en evolucion, se ordenan en distribuciones positiva y negativa segun la recompensa, y se optimiza el generador con un unico objetivo de ajuste de distribuciones. Los adaptadores de imagen se entrenaron durante 5.000 pasos con media movil exponencial (EMA) sobre cuatro objetivos distintos: GenEval, OCR, PickScore y una combinacion multi-reward (GenEval + PickScore + CLIPScore + HPSv2.1). Los de video se entrenaron en linea 1.000 pasos (Wan 1.3B, con reparto MQ:TA = 1:3) y 700 pasos (Wan 14B, con reparto TA:MQ:VQ = 7:2:1).

Los pesos se han verificado para paridad de forward bit-exacta frente a los checkpoints de entrenamiento del repositorio de GitHub. El muestreo se realiza en 4 pasos con `guidance_scale=1.0` y una secuencia de sigmas fija (`[1.0, 0.933535, 0.750749, 0.392171, 0.0]`).

## Capacidades

- Generacion de imagen texto-a-imagen en 4 pasos (NFE = 4) sobre SD3.5 Medium con Turbo LoRA.
- Generacion de video texto-a-video en 4 pasos sobre Wan 2.1 T2V (1.3B y 14B).
- Optimizacion de alineacion con prompts mediante cuatro variantes de recompensa: GenEval (seguimiento de instrucciones), OCR (renderizado de texto en imagen), PickScore (preferencia estetica) y multi-reward combinada.
- Mejora de calidad en regimen de pocos pasos sin necesidad de modelo docente ni reward model diferenciable.
- Compatibilidad con el ecosistema Diffusers y PEFT (`PeftModel.from_pretrained`).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un adaptador de difusion, no un modelo de lenguaje.
- Capacidades multilingues: no disponibles como dato explicito; dependen del codificador de texto del modelo base.

## Casos de uso

- Generacion de imagenes de producto en catalogo: montar `sd35m-pickscore-5000-ema` sobre SD3.5-M Turbo para producir imagenes de 1024x1024 en 4 pasos con buena preferencia estetica, reduciendo coste por imagen en pipelines de e-commerce.
- Creacion de carteles y graficos con texto legible: usar `sd35m-ocr-5000-ema` para escenas que requieren renderizado correcto de caracteres, como banners, mockups o infografias simples.
- Generacion de ilustraciones que siguen instrucciones complejas: `sd35m-geneval-5000-ema` esta optimizado para seguimiento de prompts con multiples objetos, atributos y relaciones espaciales, util en herramientas de diseno asistido.
- Produccion audiovisual de clips cortos: `wan21-1.3b-rcm-1000-online` permite generar video texto-a-video en 4 pasos con un modelo de 1.3B, adecuado para prototipado rapido de storyboards o contenido para redes sociales.
- Generacion de video de alta fidelidad: `wan21-14b-rcm-700-online` sobre Wan 2.1 14B rCM para clips con mayor calidad visual en produccion de anuncios o previsualizacion cinematografica, aceptando el coste de VRAM del modelo de 14B.
- Investigacion en RL para modelos generativos: los adaptadores sirven como referencia reproducible para comparar objetivos de recompensa (GenEval, OCR, PickScore, multi-reward) manteniendo el mismo modelo base y el mismo regimen de 4 pasos.
- Ajuste fino ligero en produccion: al ser LoRA de 75,2 MB, se pueden versionar, servir y sustituir rapidamente en un servidor Diffusers sin recargar el transformer completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia el articulo arXiv:2612.03900 y la pagina del proyecto, pero no incluye tablas numericas de metricas (GenEval, PickScore, CLIPScore, HPSv2.1, VBench u otras) en el texto proporcionado.

## Requisitos de hardware

- Adaptadores de imagen (SD3.5-M): el transformer SD3.5 Medium en BF16 ocupa aproximadamente 4-5 GB; con el pipeline completo (VAE y codificadores de texto) se recomienda al menos 12-16 GB de VRAM. Cabe en GPUs consumer como RTX 4090 (24 GB) y, con offloading, en RTX 4080 o 3090.
- Adaptador Wan 1.3B: el modelo base de 1.3B en BF16 requiere del orden de 8-12 GB de VRAM contando componentes auxiliares; viable en RTX 4090 y GPUs de 16 GB o mas.
- Adaptador Wan 14B: el modelo base de 14B en BF16 supera los 28 GB solo en pesos, por lo que se recomienda A100 40/80 GB, H100 o configuraciones multi-GPU; en consumer solo es viable con cuantizacion u offloading agresivo.
- Despliegue: Diffusers + PEFT para los adaptadores; el ejemplo oficial usa `StableDiffusion3Pipeline` con `PeftModel`. Para video, el pipeline correspondiente de Wan en Diffusers.
- Latencia y throughput: no disponibles en la informacion proporcionada. El regimen de 4 pasos reduce el coste frente a los 20-50 pasos habituales de los modelos de difusion no destilados.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiffusionPOND (SD3.5-M LoRA) | Adaptador LoRA RL sobre difusion | 75,2 MB de adaptador | 4 (NFE) | Apache 2.0 | Hugging Face |
| DiffusionPOND (Wan 2.1 LoRA) | Adaptador LoRA RL sobre video | 188,8 MB / 838,9 MB | 4 (NFE) | Apache 2.0 | Hugging Face |
| SD3.5 Medium + Turbo LoRA (base) | Modelo de difusion destilado | ~2.500 M | 4 | Stability Community / comercial | Hugging Face |
| Wan 2.1 T2V 1.3B rCM (base) | Modelo de video destilado | 1.300 M | 4 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado (metricas) en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas como FLUX.1, SDXL-Turbo u otros modelos de pocos pasos.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere descargar y cargar el modelo base correspondiente (SD3.5 Medium, Wan 2.1) y, en el caso de imagen, fusionar previamente el Turbo LoRA de TensorArt en FP32.
- El adaptador esta especializado por recompensa: `pickscore` favorece estetica, `ocr` favorece texto legible, `geneval` favorece seguimiento de instrucciones; usar el checkpoint equivocado puede degradar el aspecto deseado.
- Solo funciona en regimen de 4 pasos con la secuencia de sigmas y `guidance_scale=1.0` indicadas; desviarse de esa configuracion puede romper la paridad con el entrenamiento.
- Riesgo de alucinacion visual y de artefactos propio de los modelos de difusion de pocos pasos; no hay garantia de fidelidad factual en escenas complejas.
- Sesgos: no documentados en la informacion disponible; hereda los sesgos de los datasets de entrenamiento del modelo base y de los reward models empleados (PickScore, CLIPScore, HPSv2.1, GenEval, OCR).
- Licencia Apache 2.0 para los adaptadores, pero el uso comercial esta condicionado por la licencia del modelo base (SD3.5 Medium tiene su propia licencia de Stability AI; Wan 2.1 es Apache 2.0).
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y fue creado en diciembre de 2026: madurez y soporte comunitario limitados.
- No hay informacion sobre cuantizacion oficial ni sobre soporte en llama.cpp/Ollama (no aplica a difusion); el despliegue recomendado es Diffusers + PEFT.

## Enlaces

- Hugging Face: https://huggingface.co/Tencent-TEXCH/DiffusionPOND
- Articulo arXiv: https://arxiv.org/abs/2612.03900
- Pagina del proyecto: https://zhenglin-cheng.com/diffusion_pond/
- Repositorio GitHub: https://github.com/Tencent-TEXCH/DiffusionPOND
- Modelo base imagen: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium
- Turbo LoRA: https://huggingface.co/tensorart/stable-diffusion-3.5-medium-turbo
- Modelo base video 1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- Modelo base video 14B: https://huggingface.co/Wan-AI/Wan2.1-T2V-14B-Diffusers
