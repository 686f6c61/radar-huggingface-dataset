# speakleash/Bielik-11B-v3.2-DFlash2-MLX-8bit

## Resumen

Bielik-11B-v3.2-DFlash2-MLX-8bit es un modelo borrador (draft model) para decodificacion especulativa, publicado por el proyecto SpeakLeash en formato MLX con cuantizacion afina de 8 bits. No es un modelo de lenguaje autonomo: se utiliza junto a un export local en MLX del modelo objetivo Bielik-11B-v3.2-Instruct para acelerar la generacion de tokens mediante la tecnica DFlash2, un esquema de seleccion de candidatos con mascara entrenada.

El repositorio contiene unicamente los pesos del borrador y su token de mascara entrenado, con un total de 1.234.060.544 parametros en safetensors y un tamano de 1,3 GB. El modelo base declarado es SPKL-Internal/Bielik-11B-v3.2-DFlash2, y la licencia es Apache 2.0.

Su relevancia es practica: permite reducir la latencia de inferencia del modelo Bielik de 11B en entornos Apple Silicon (MLX) sin modificar el modelo objetivo, manteniendo el selector de candidatos y el embedding de mascara en precision BF16. La publicacion es reciente (diciembre de 2026) y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (etiqueta qwen3), borrador para decodificacion especulativa DFlash2 |
| Parametros totales | 1.234.060.544 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afina de 8 bits con grupos de 64; selector de candidatos DFlash2 y embedding de mascara en BF16 |
| Idiomas soportados | no disponible (el modelo base Bielik esta orientado al polaco) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

Se trata de un modelo borrador disenado para decodificacion especulativa con el esquema DFlash2. El borrador propone tokens candidatos que el modelo objetivo (Bielik-11B-v3.2-Instruct en MLX) verifica en paralelo, lo que reduce el numero de pasos de decodificacion y, por tanto, la latencia. La innovacion principal es el selector de candidatos DFlash2 junto con un embedding de mascara entrenado, que se conservan en BF16 para no degradar la calidad de la seleccion; el resto de pesos del borrador se cuantiza en 8 bits afines con grupos de 64.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El checkpoint de origen corresponde a la revision `8e81ebba9c16703b5a61b3093aaf4cbae2f1de23` del modelo base. El runtime requiere MLX 0.32.4, mlx-lm 0.32.2 y una version fijada del runtime de z-lab; el adaptador incluido carga el borrador y su token de mascara.

## Capacidades

- Aceleracion de decodificacion especulativa: genera tokens candidatos que el modelo objetivo Bielik-11B-v3.2-Instruct valida, reduciendo la latencia de inferencia.
- Integracion con MLX: pensado para ejecutarse en Apple Silicon mediante mlx-lm y el runtime de z-lab.
- Carga mediante adaptador: el paquete incluye `load_draft` y utilidades de generacion en streaming (`upstream.stream_generate`).
- No es un modelo autonomo: no genera respuestas por si mismo sin el modelo objetivo.
- Soporte de plantillas de chat: el ejemplo usa `apply_chat_template` del tokenizer del modelo objetivo.
- Capacidades multilingues: no disponible; el modelo base Bielik esta enfocado al polaco.
- Tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Aceleracion de inferencia local en Mac: desplegar Bielik-11B-v3.2-Instruct en un Mac con Apple Silicon usando el borrador para reducir la latencia por token en tareas interactivas.
- Chat interactivo de baja latencia: usar el streaming de `upstream.stream_generate` para obtener respuestas progresivas en una interfaz conversacional.
- Evaluacion de tecnicas de decodificacion especulativa: comparar el rendimiento de DFlash2 frente a decodificacion autoregresiva estandar sobre el mismo modelo objetivo.
- Prototipado de asistentes en polaco: el modelo base Bielik esta orientado al polaco, por lo que el borrador sirve para prototipos en ese idioma en entornos MLX.
- Investigacion en cuantizacion: estudiar el impacto de mantener el selector de candidatos y el embedding de mascara en BF16 mientras el resto de pesos va en 8 bits.
- Pipelines de generacion por lotes en local: reducir el coste temporal de generar multiples respuestas con el modelo objetivo en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada: el borrador ocupa 1,3 GB en disco; en memoria, el modelo objetivo Bielik-11B en MLX requiere una cantidad adicional no especificada en la informacion disponible.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente para alojar el modelo objetivo de 11B; no se especifican modelos concretos.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no hay datos para GPUs NVIDIA.
- Opciones de despliegue: MLX 0.32.4, mlx-lm 0.32.2 y runtime fijado de z-lab (`z-lab/dflash`, commit `1a3834c3`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros borradores de decodificacion especulativa comparables en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo Bielik-11B-v3.2-Instruct en MLX para funcionar.
- Dependencia de versiones concretas: MLX 0.32.4, mlx-lm 0.32.2 y un commit especifico del runtime de z-lab; otras versiones pueden no ser compatibles.
- Solo MLX: el formato y el runtime estan orientados a Apple Silicon; no es directamente usable en CUDA o llama.cpp.
- Idiomas: no se documentan idiomas soportados; el modelo base esta orientado al polaco.
- Sesgos y alucinacion: no disponible en la informacion proporcionada; al ser un borrador, los sesgos dependen del modelo objetivo.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo objetivo y del runtime de z-lab.
- Sin datos de benchmarks ni de rendimiento real: no se puede garantizar la mejora de latencia sin medicion propia.

## Enlaces

- Hugging Face: https://huggingface.co/speakleash/Bielik-11B-v3.2-DFlash2-MLX-8bit
- Modelo base (referencia): SPKL-Internal/Bielik-11B-v3.2-DFlash2
- Repositorio del runtime: https://github.com/z-lab/dflash
- Fichero del runtime usado: https://raw.githubusercontent.com/z-lab/dflash/1a3834c3bcadca24a3b996ef102ec8dd957514a0/dflash/model_mlx.py
