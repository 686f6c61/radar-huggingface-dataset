# Xylolabs/Qwen3-4B-Base-GGUF

## Resumen

Xylolabs/Qwen3-4B-Base-GGUF es una cuantizacion en formato GGUF del modelo base Qwen/Qwen3-4B-Base, publicada por Xylolabs para su uso con llama.cpp. El archivo principal es una cuantizacion Q4_K_M de 2,50 GB que reproduce la siguiente prediccion de token del modelo BF16 original en el 90,9 % de los casos sobre texto reservado (held-out), con una divergencia KL de 0,0362.

El modelo subyacente es Qwen3-4B-Base, un transformer de 4.022.468.096 parametros (aproximadamente 4,02 mil millones) entrenado por el equipo Qwen y documentado en el informe tecnico arXiv:2505.09388. Al tratarse de un modelo base (sin ajuste de instrucciones), su uso natural es la continuacion de texto y el ajuste fino posterior, no el dialogo directo.

Es relevante ahora porque permite ejecutar un modelo de 4B en GPU de consumo de 6-12 GB con contextos de hasta 32K, manteniendo una fidelidad alta respecto al BF16 y con licencia Apache 2.0, lo que facilita su integracion en entornos de desarrollo locales y pipelines propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-4B-Base) |
| Parametros totales | 4.022.468.096 (aprox. 4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K (segun la model card, para el perfil de memoria indicado) |
| Tipos de cuantizacion | Q4_K_M (archivo principal de 2,50 GB) |
| Idiomas soportados | Ingles (en), coreano (ko), arabe segun tag de Hub |
| Licencia | Apache License 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna ni el proceso de entrenamiento del modelo original; solo indica que se trata de una conversion y cuantizacion de Qwen/Qwen3-4B-Base. Segun el informe tecnico citado (arXiv:2505.09388), el modelo subyacente es un transformer denso de aproximadamente 4,02B de parametros publicado por Qwen. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en el modelo base.

La innovacion tecnica documentada en esta publicacion es el proceso de cuantizacion: se compara el GGUF Q4_K_M con el GGUF BF16 de referencia sobre WikiText-2 y texto reservado, midiendo divergencia KL y acuerdo Top-1. Los resultados son KL de 0,0408 y Top-1 del 90,6 % en WikiText-2, y KL de 0,0362 y Top-1 del 90,9 % en texto reservado. No hay innovaciones de arquitectura propias de Xylolabs; el valor esta en la fidelidad de la cuantizacion.

## Capacidades

- Generacion de texto autoregresiva y continuacion de prompts, propia de un modelo base.
- Razonamiento y codigo: heredados del modelo base Qwen/Qwen3-4B-Base, aunque sin ajuste instruccional no siguen ordenes de forma fiable.
- Capacidades multilingues limitadas segun los metadatos a ingles, coreano y arabe (este ultimo via tag).
- Inferencia local con llama.cpp y compatibilidad con endpoints (tag endpoints_compatible).
- No dispone de modo de razonamiento explicito, tool calling, vision ni audio documentados en la informacion disponible.
- Util como punto de partida para ajuste fino supervisado (SFT) y cuantizacion adicional.

## Casos de uso

- Completado de texto local en editor o IDE: el modelo puede recibir un prefijo (prompt.txt) y continuarlo con `llama-completion -no-cnv`, encajando en GPU de 6-12 GB gracias al tamano de 2,50 GB del Q4_K_M.
- Ajuste fino especifico de dominio: al ser un modelo base de 4B con licencia Apache 2.0, se puede partir de el para SFT en tareas verticales (documentacion tecnica, codigo, textos en coreano) antes de cuantizar de nuevo.
- Prototipado de pipelines de generacion en pipelines de CI/CD: la compatibilidad con llama.cpp cd959ba permite ejecutar pruebas de generacion en runners con GPU de consumo.
- Experimentacion academica con contextos largos: el soporte de 32K permite estudiar comportamiento en prompts extensos con un coste de memoria reducido.
- Servicio interno de generacion en Apple Silicon: la model card indica que Q4_K_M encaja en Macs con Apple Silicon para contextos de 32K.
- Evaluacion de cuantizaciones: el repositorio publica metricas KL y Top-1 frente al BF16, por lo que sirve como referencia para comparar otras cuantizaciones de Qwen3-4B-Base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de fidelidad de la cuantizacion frente al GGUF BF16:

| Metrica | Xylolabs Q4_K_M (2,50 GB) |
|---|---:|
| WikiText-2 KL | 0,0408 |
| WikiText-2 Top-1 | 90,6 % |
| Held-out KL | 0,0362 |
| Held-out Top-1 | 90,9 % |

## Requisitos de hardware

- VRAM estimada: Q4_K_M de 2,50 GB; la model card indica que con contexto de 32K encaja en GPU de 6 GB o superiores y en Apple Silicon Mac. Para 32K con comodidad se recomienda un GPU de 12 GB (tambien indicado en la model card).
- GPU recomendadas: cualquier GPU consumer con 6-12 GB (por ejemplo, RTX 3060/4070/4090); en gama profesional, A100 o H100 son sobredimensionados para este tamano.
- Cabe en consumer GPU: si, desde 6 GB de VRAM a contexto 32K.
- Opciones de despliegue: llama.cpp (version cd959ba o posterior, segun la model card), usando `llama-completion -hf Xylolabs/Qwen3-4B-Base-GGUF:Q4_K_M`. No se documentan otras opciones (vLLM, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponibles; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Base-GGUF (Q4_K_M) | 4,02B | 32K | Apache 2.0 | Cuantizacion GGUF; Top-1 90,9 % frente a BF16 en held-out |
| Qwen/Qwen3-4B-Base (BF16) | 4,02B | no disponible | Apache 2.0 | Modelo original; mayor huella de memoria |
| Otras cuantizaciones de Qwen3-4B-Base | 4,02B | no disponible | Apache 2.0 | La model card remite a BENCHMARKS.md para comparar con otros publicadores, sin datos en la informacion disponible |

No se dispone en la informacion proporcionada de comparativas con modelos de otros autores en terminos de rendimiento en tareas.

## Limitaciones y advertencias

- Es un modelo base: no esta ajustado para seguir instrucciones ni para mantener conversaciones, por lo que su salida puede ser incoherente si se usa como asistente.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; al no haber ajuste instruccional, puede continuar texto de forma plausible pero incorrecta.
- Cobertura idiomatica limitada segun los metadatos (en, ko y ar); el castellano no figura entre los idiomas declarados.
- La fidelidad de cuantizacion no es total: el 9,1 % del texto reservado difiere del BF16 en la siguiente prediccion de token.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribucion del modelo base Qwen.
- Requiere llama.cpp cd959ba o posterior; versiones anteriores pueden no cargar el archivo correctamente.
- No hay informacion sobre sesgos especificos ni sobre evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-base-gguf/
- Informe tecnico Qwen3 (arXiv): https://arxiv.org/abs/2505.09388
- Repositorio llama.cpp (commit cd959ba): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Archivo de benchmarks citado: https://huggingface.co/Xylolabs/Qwen3-4B-Base-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3-4B-Base-GGUF/blob/main/LICENSE
