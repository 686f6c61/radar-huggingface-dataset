# speakleash/Bielik-11B-v3.2-DFlash2-MLX-4bit

## Resumen

Bielik-11B-v3.2-DFlash2-MLX-4bit es un modelo borrador (draft) para decodificacion especulativa, publicado por SpeakLeash y empaquetado en formato MLX cuantizado a 4 bits. No es un modelo generativo autonomo: es el componente «draft» que se empareja con un export local en MLX del modelo objetivo Bielik-11B-v3.2-Instruct para acelerar la generacion mediante decodificacion especulativa DFlash2. El modelo base declarado es SPKL-Internal/Bielik-11B-v3.2-DFlash2, y el checkpoint fuente corresponde a la revision `8e81ebba9c16703b5a61b3093aaf4cbae2f1de23`.

El repositorio pesa aproximadamente 0,7 GB y los pesos en safetensors suman 1.234.060.544 parametros (unos 1,23 mil millones), muy por debajo de los 11B del modelo objetivo, lo que es coherente con la funcion de borrador ligero. La cuantizacion es afina de 4 bits con grupos de 64, mientras que el selector de candidatos DFlash2 y el embedding de mascara entrenado conservan precision BF16.

Su relevancia actual es practica: permite acelerar la inferencia de Bielik-11B en hardware Apple Silicon mediante MLX, reduciendo el coste por token generado sin alterar la calidad del modelo objetivo, ya que la verificacion final la realiza el modelo grande. Requiere MLX 0.32.4, mlx-lm 0.32.2 y un runtime z-lab fijado a una revision concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador (draft) para decodificacion especulativa DFlash2, exportado a MLX; basado en la familia Bielik v3.2 (linaje Qwen3 segun tags) |
| Parametros totales | 1.234.060.544 (segun safetensors) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afina con grupos de 64; selector DFlash2 y embedding de mascara en BF16 |
| Idiomas soportados | no disponible (el modelo objetivo Bielik esta orientado al polaco; el ejemplo de la model card usa prompt en polaco) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, libreria mlx |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa disenado para el esquema DFlash2. Incorpora un selector de candidatos DFlash2 y un embedding de mascara entrenado, ambos mantenidos en BF16, mientras que el resto de los pesos se cuantiza a 4 bits afina con grupos de 64 para reducir el tamano del repositorio a unos 0,7 GB. No se trata de un transformer generativo completo independiente, sino de un componente auxiliar que propone tokens que el modelo objetivo verifica.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El linaje declarado en los tags apunta a la familia Qwen3 y a Bielik v3.2, pero no se aportan datos sobre la innovacion tecnica mas alla del propio mecanismo DFlash2 de seleccion de candidatos. El adaptador incluido carga el borrador junto con su token de mascara entrenado.

## Capacidades

- Generacion especulativa de tokens como borrador para acelerar el modelo objetivo Bielik-11B-v3.2-Instruct en MLX.
- Seleccion de candidatos mediante el mecanismo DFlash2, con verificacion posterior por parte del modelo grande.
- Integracion con runtime z-lab (revision fijada) y con mlx-lm para streaming de generacion.
- Soporte de plantilla de chat a traves del tokenizer del modelo objetivo.
- No es un modelo autonomo: no se documentan capacidades propias de razonamiento, codigo, matematicas, vision, tool calling ni agentes.
- Capacidades multilingues: no disponibles de forma explicita; el ejemplo de la model card emplea polaco.

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: se empareja con el export MLX de Bielik-11B-v3.2-Instruct para reducir la latencia de generacion mediante decodificacion especulativa, aprovechando el bajo coste del borrador de 1,23 mil millones de parametros.
- Despliegue de asistentes conversacionales en portatiles Mac: el borrador ligero permite mantener respuestas interactivas con el modelo grande como verificador, sin necesidad de GPU dedicada.
- Prototipado de pipelines de generacion con MLX: sirve para validar el flujo `load_draft` + `stream_generate` antes de integrar el modelo en produccion.
- Investigacion en decodificacion especulativa: util para experimentar con el esquema DFlash2 y medir ganancias de throughput frente a decodificacion autoregresiva estandar.
- Entornos con memoria limitada: el repositorio de 0,7 GB y la cuantizacion a 4 bits reducen la huella del borrador frente a una version en precision completa.
- Reproducibilidad de experimentos: la revision fijada del checkpoint fuente y del runtime z-lab permite replicar resultados de forma determinista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para el borrador: en torno a 0,7 GB en disco; en memoria, aproximadamente 1 GB en 4 bits mas las capas BF16 del selector y embedding.
- Hardware objetivo: Apple Silicon con MLX (el formato es MLX, no CUDA).
- GPU dedicadas (A100, H100, RTX 4090): no aplicables directamente, ya que el export es MLX; para CUDA seria necesario otro formato.
- Cabe en cualquier Mac con memoria unificada suficiente para alojar ademas el modelo objetivo de 11B (se recomienda un minimo practico de 16 GB, mas cuanto mayor sea la cuantizacion del objetivo).
- Opciones de despliegue: MLX 0.32.4, mlx-lm 0.32.2 y runtime z-lab en la revision `1a3834c3bcadca24a3b996ef102ec8dd957514a0`.
- Latencia y throughput: no disponibles; dependen del modelo objetivo y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bielik-11B-v3.2-DFlash2-MLX-4bit | 1,23 B (borrador) | no disponible | Draft para decodificacion especulativa en MLX | apache-2.0 | Hugging Face |
| Bielik-11B-v3.2-Instruct (objetivo) | ~11 B | no disponible | Modelo generativo completo | no disponible en esta ficha | Hugging Face |
| Borradores EAGLE/Medusa equivalentes | variable | no disponible | Decodificacion especulativa | variable | variable |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: usarlo sin el modelo objetivo Bielik-11B-v3.2-Instruct no produce generacion valida.
- Dependencia estricta de versiones: MLX 0.32.4, mlx-lm 0.32.2 y el runtime z-lab en una revision concreta; otras versiones pueden romper la compatibilidad.
- Formato exclusivo MLX: no es directamente utilizable en vLLM, llama.cpp, Ollama ni TGI sin conversion.
- Sesgos y alucinaciones: no documentados para el borrador; heredara en la practica el comportamiento del modelo objetivo.
- Idiomas: no se declaran idiomas soportados; el ejemplo usa polaco, coherente con el linaje Bielik.
- Contexto maximo: no disponible, por lo que no se puede garantizar su comportamiento en ventanas largas.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo objetivo y del runtime z-lab antes de desplegar en produccion.
- Repositorio con 0 descargas y 0 likes: modelo muy reciente y sin validacion comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/speakleash/Bielik-11B-v3.2-DFlash2-MLX-4bit
- Modelo base: https://huggingface.co/SPKL-Internal/Bielik-11B-v3.2-DFlash2
- Runtime z-lab DFlash (revision fijada): https://raw.githubusercontent.com/z-lab/dflash/1a3834c3bcadca24a3b996ef102ec8dd957514a0/dflash/model_mlx.py
- Repositorio z-lab DFlash: https://github.com/z-lab/dflash
