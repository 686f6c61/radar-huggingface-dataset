# yusufpapurcu/papurcu-Bilge-gemma3-27b-translate-mlx-8bit

## Resumen

Bilge-gemma3-27b-translate es un modelo de traduccion automatica derivado de Gemma 3 27B, desarrollado originalmente por BILGEM-AI (Instituto de Investigacion de Tecnologias de la Informacion y Seguridad de Turquia, dependiente del TUBITAK). El modelo esta especializado en traduccion bidireccional entre turco (tr) e ingles (en), partiendo de la base multimodal y multilingue de Gemma 3 y aplicando un ajuste fino supervisado sobre pares de traduccion.

La version aqui descrita es una cuantizacion de 8 bits en formato MLX, publicada por el usuario yusufpapurcu, pensada para ejecucion en hardware Apple Silicon mediante el framework MLX de Apple. El repositorio pesa 28,7 GB y contiene 27.009.346.304 parametros totales en safetensors. Se trata de un derivado comunitario, no oficial, del modelo original de BILGEM-AI.

Su relevancia radica en dos factores: por un lado, ofrece una ruta de despliegue local en Macs con chip M-series para un modelo de 27B especializado en traduccion, un caso de uso donde la calidad linguistica importa mas que la generacion creativa; por otro, el acceso esta restringido (gated) y sujeto a la licencia Gemma, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Gemma 3 27B) |
| Parametros totales | 27.009.346.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (Gemma 3 27B soporta hasta 128K tokens, pero la ficha del derivado no lo confirma) |
| Tipos de cuantizacion | 8 bits (MLX), segun el nombre del repositorio |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es Gemma 3 27B, un transformer decoder-only de Google DeepMind con atencion por ventanas deslizantes y atencion global intercaladas, disenado para contexto largo y capacidades multimodales (vision). Sobre esa base, BILGEM-AI aplico un ajuste fino orientado a traduccion turco-ingles, aunque la informacion disponible no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La version de yusufpapurcu es una conversion a MLX con cuantizacion de 8 bits, lo que reduce el peso desde los aproximadamente 54 GB en bf16 hasta los 28,7 GB del repositorio. No se dispone de informacion sobre la innovacion tecnica del ajuste fino original, ni sobre el proceso de calibracion de la cuantizacion.

## Capacidades

- Traduccion bidireccional turco-ingles, tanto en direccion tr→en como en→tr.
- Generacion de texto conversacional en turco e ingles.
- Hereda de Gemma 3 la capacidad de manejar contextos largos, aunque el limite efectivo del derivado no esta documentado.
- Soporte de tool calling y function calling: no confirmado para este derivado.
- Razonamiento multi-paso y uso como agente: no confirmado.
- Capacidades multimodales (vision): el modelo base las tiene, pero el ajuste fino de traduccion y la cuantizacion no garantizan que se conserven.
- Modo thinking explicito: no disponible.

## Casos de uso

- Traduccion de documentacion tecnica turco-ingles: el modelo puede procesar parrafos largos y mantener terminologia consistente en un dominio acotado, aprovechando el ajuste fino especifico.
- Localizacion de interfaces y cadenas de software: util para equipos que mantienen productos con version turca e inglesa y necesitan traducciones coherentes entre releases.
- Atencion al cliente bilingue: gestion de conversaciones multi-turno donde el usuario alterna turco e ingles, con contexto suficiente para mantener el hilo.
- Traduccion de articulos y contenido editorial: para medios o blogs que publican en ambos idiomas y requieren un primer borrador de calidad antes de la revision humana.
- Preprocesamiento de datasets multilingues: traduccion masiva de corpus turcos a ingles para alimentar pipelines de entrenamiento o analisis, ejecutable localmente en Apple Silicon.
- Investigacion en traduccion automatica: como linea base ajustada para comparar con modelos genericos en el par tr-en, especialmente en entornos con requisitos de privacidad que impiden usar APIs en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: al menos 32 GB de memoria unificada para cargar los 28,7 GB de pesos en 8 bits, mas overhead de contexto y cache KV.
- Hardware objetivo: Apple Silicon con MLX (chips M1/M2/M3/M4 Pro, Max o Ultra). Un Mac con 36 GB o mas de memoria unificada es el minimo practico; 64 GB o mas recomendable para contextos largos.
- GPU NVIDIA: no es la ruta nativa de este repositorio (formato MLX). Para CUDA habria que usar el modelo base en otro formato.
- Cabe en GPU consumer: en el ecosistema Apple, si, en configuraciones Max/Ultra. En NVIDIA consumer (RTX 4090 con 24 GB) no cabria en 8 bits sin offloading.
- Opciones de despliegue: MLX (mlx-lm) es la via directa; para otras plataformas habria que reconvertir desde el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-gemma3-27b-translate (MLX 8-bit) | 27B | no disponible | tr, en | Gemma | Gated en HF |
| Gemma 3 27B (base) | 27B | 128K | multilingue | Gemma | Publico en HF |
| NLLB-200 (Meta) | hasta 54B | 512 tokens | 200 idiomas | CC-BY-NC | Publico en HF |
| Helsinki-NLP opus-mt-tr-en | ~75M | 512 tokens | tr, en | CC-BY | Publico en HF |

Frente a Gemma 3 27B, este derivado sacrifica cobertura multilingue y multimodalidad a cambio de especializacion en tr-en. Frente a NLLB-200, ofrece un tamano menor y una licencia mas permisiva para uso comercial (Gemma permite uso comercial con condiciones), pero cubre solo dos idiomas. Frente a los modelos opus-mt de Helsinki-NLP, la diferencia de tamano es de dos ordenes de magnitud, con la calidad esperada a favor del modelo grande en textos complejos.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar las condiciones de Hugging Face y de la licencia Gemma antes de descargar.
- Licencia Gemma: el uso comercial esta permitido con condiciones (atribucion, restricciones de uso aceptable); conviene revisar los terminos antes de integrarlo en produccion.
- Solo cubre turco e ingles: no es un modelo multilingue general pese a su base.
- Riesgo de alucinacion en traduccion: como todo modelo generativo, puede inventar contenido en pasajes ambiguos, terminos tecnicos poco frecuentes o entradas muy largas.
- Sesgos heredados: el ajuste fino no elimina los sesgos del corpus de entrenamiento original de Gemma 3.
- Cuantizacion de 8 bits: puede degradar ligeramente la calidad frente al modelo en bf16, especialmente en matices gramaticales del turco (aglutinante y sensible a sufijos).
- Formato MLX: no es directamente portable a CUDA sin reconversion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad para este derivado concreto.
- Repositorio comunitario: no es una publicacion oficial de BILGEM-AI ni de Google, por lo que el soporte y las actualizaciones no estan garantizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yusufpapurcu/papurcu-Bilge-gemma3-27b-translate-mlx-8bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- Framework MLX: https://github.com/ml-explore/mlx
- Gemma 3 (Google DeepMind): https://huggingface.co/google/gemma-3-27b-it
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
