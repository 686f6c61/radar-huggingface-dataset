# OMyFish/SuperBigModel

## Resumen

SuperBigModel (miniGPTv2) es un modelo de lenguaje de tipo GPT-2 implementado desde cero en PyTorch por el usuario OMyFish, con aproximadamente 124M a 128M de parametros. Se distribuye como proyecto educativo con todo el codigo de definicion del modelo, los scripts de entrenamiento y los pesos de distintas fases experimentales, e incluye una variante con vocabulario de MiniMind2 (6.400 tokens) y otra con vocabulario de Qwen3 (151.669 tokens).

El modelo se entrena en dos etapas: un pretrain con 2B-2,5B tokens de corpus mixto chino-ingles (enciclopedias, libros, codigo, matematicas y textos largos de comunidad) y un SFT con formato ChatML para instrucciones. Su relevancia es puramente didactica: muestra el ciclo completo de construccion de un transformer autorregresivo, preentrenamiento y ajuste supervisado en un tamano manejable.

La longitud de contexto es de solo 1.024 tokens, lo que junto a su escala lo limita a experimentos de laboratorio y no a aplicaciones de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (Pre-Norm, atencion causal multi-cabeza, GELU FFN, posicion absoluta) |
| Parametros totales | ~124M (variante MiniMind2) / ~128M (variante Qwen3) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino e ingles |
| Licencia | mitnc-1.0 (license: other) |
| Formato de pesos | .pth (PyTorch), incluyen model, optimizer y config |

Configuracion por variante extraida de la model card:

| Variante | Tokenizer / vocab | dim / capas / cabezas | Weight tying | Parametros |
|---|---|---|---|---|
| MiniMind2 vocab | jingyaogong/MiniMind2 (6.400) | 768 / 16 / 12 | No | ~124M |
| Qwen3 vocab | Qwen3 (151.669) | 512 / 16 / 8 | Si | ~128M |

## Arquitectura y entrenamiento

`miniGPTv2` sigue el diseno clasico de GPT-2: normalizacion previa (Pre-Norm), atencion causal multi-cabeza, feed-forward con activacion GELU y codificacion posicional absoluta. No emplea atencion lineal, decodificacion especulativa ni mecanismos tipo MoE o SSM. La variante con vocabulario de Qwen3 comparte pesos entre la capa de embeddings y la cabeza de salida, mientras que la de MiniMind2 no.

El pretrain se realizo en precision mixta FP16 sobre aproximadamente 2B-2,5B tokens de corpus mixto en chino e ingles que incluye enciclopedias, libros electronicos, codigo, matematicas y textos largos de comunidad. La segunda etapa es un SFT con formato ChatML (`<|im_start|>` / `<|im_end|>`). La model card no describe el uso de RLHF, DPO ni otras tecnicas de alineacion.

## Capacidades

- Generacion de texto autorregresiva basica en chino e ingles.
- Seguimiento de instrucciones limitado tras el SFT con formato ChatML.
- Codificacion y matematicas elementales, limitadas por el corpus y la escala del modelo.
- Conversacion de un turno en formato ChatML; no hay soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes, razonamiento multi-paso, modo thinking, vision ni audio.
- Capacidad multilingue restringida a los dos idiomas del corpus (chino e ingles).

## Casos de uso

- Aprendizaje del ciclo completo de entrenamiento de un LLM: el repositorio incluye definicion del modelo y scripts de pretrain y SFT para replicar experimentos en una sola GPU.
- Experimentos de ablacion sobre vocabulario y estrategias de muestreo: la model card indica que se comparan variantes con distinto tokenizer, mezcla de corpus y decodificacion.
- Docencia universitaria de arquitecturas transformer: el codigo de `miniGPTv2` es autoexplicativo y ligero, adecuado para estudiar atencion causal, Pre-Norm y embeddings.
- Generacion de texto de dominio general en chino o ingles para bots de prueba de concepto, aceptando la baja calidad resultante de los 124M-128M parametros.
- Comparativa de tokenizadores: permite medir el efecto de un vocabulario de 6.400 frente a uno de 151.669 tokens sobre perdida y latencia en un mismo arquitectura.
- Laboratorio de SFT con formato ChatML: fordadamente limitado a dialogos de menos de 1.024 tokens, sirve para demostrar el pipeline de datos de instruccion y evaluacion de modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en FP32: aproximadamente 0,5 GB de VRAM para 124M-128M parametros, mas overhead de activaciones; cabe sin problemas en cualquier GPU consumer.
- Inferencia en FP16: aproximadamente 0,25 GB de VRAM, viable en GPU integradas y en CPU.
- GPU recomendadas: cualquier GPU consumer (GTX 1060 6GB, RTX 3060, RTX 4090) o incluso CPU para pruebas puntuales.
- Despliegue: al ser una implementacion PyTorch propia no es compatible directamente con vLLM, TGI, llama.cpp ni Ollama; debe cargarse con la clase `miniGPTv2` del repositorio y un `AutoTokenizer` de `Qwen/Qwen3-0.6B` o `jingyaogong/MiniMind2` segun la variante.
- Latencia y throughput: no disponibles; son irrisorios frente a modelos modernos del mismo tamano debido a la ausencia de optimizaciones como KV cache documentada.

El repositorio ocupa 15,3 GB porque incluye pesos de multiples experimentos con estados del optimizador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokenizer | Licencia | Formato |
|---|---|---|---|---|---|
| SuperBigModel | ~124M-128M | 1.024 | MiniMind2 o Qwen3 | mitnc-1.0 | .pth |
| MiniMind2 | ~26M-208M (segun variante) | 32.768 (segun versiones publicadas) | propio | Apache 2.0 (segun repo) | safetensors / PyTorch |
| GPT-2 (OpenAI) | 124M-1.5B | 1.024 | GPT-2 BPE | MIT | PyTorch, TF |
| Qwen3-0.6B | ~0,6B | 32.768 | Qwen3 | Apache 2.0 | safetensors |

## Limitaciones y advertencias

- La propia model card declara que la capacidad del modelo es "muy baja" y que solo sirve para docencia y experimentos personales.
- Sesgos de idioma y de contenido derivados de un corpus pequeno de 2B-2,5B tokens sin filtrado documentado.
- Riesgo alto de alucinacion: sin datos de evaluacion ni de alineacion adicional.
- Contexto de solo 1.024 tokens impide tareas de documentos largos o conversaciones extensas.
- La licencia es `mitnc-1.0` (license: other), distinta de la MIT estandar; las condiciones exactas de uso comercial dependen del texto de la licencia enlazado y conviene revisarlas antes de utilizar el modelo en productos.
- Los pesos estan en `.pth` y no exponen un formato estandar como safetensors; no hay conversion oficial a GGUF ni integracion en `transformers` como `AutoModel`.
- Los pesos incluyen estado del optimizador, lo que infla el repositorio a 15,3 GB para un modelo de 124M-128M parametros.
- No hay resultados de benchmark publicados, por lo que no se puede comparar objetivamente su rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OMyFish/SuperBigModel
- Blog acompanante: https://www.bilibili.com/opus/1281995382231924776
- Licencia mitnc-1.0: https://github.com/the-shop/mitnc/blob/main/LICENSE
- Tokenizer MiniMind2: https://huggingface.co/jingyaogong/MiniMind2
- Tokenizer Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
