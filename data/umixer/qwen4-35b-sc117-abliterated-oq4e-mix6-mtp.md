# umixer/Qwen4-35B-SC117-abliterated-oq4e-mix6-mtp

## Resumen

Qwen4-35B-SC117-abliterated-oq4e-mix6-mtp es una cuantizacion de 4/6 bits del modelo multimodal Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35B parametros totales y 3B activos que procesa imagen y texto. Lo publica el usuario umixer en Hugging Face y deriva de un ensamblaje byte a byte de los packs oficiales de mlx-community (oQ4e-mtp y oQ6e-mtp), sobre el que se ha transplantado la direccion de rechazo eliminada (abliteration) del modelo SC117.

La particularidad de esta ficha es doble: por un lado, es una build "abliterated", es decir, se ha suprimido la direccion de rechazo en el espacio residual para que el modelo no se niegue a responder; por otro, la cuantizacion es mixta (expertos enrutados a 4 bits, capas de borde y backbone a 6 bits, esqueleto a 8 bits) con un promedio efectivo de 6,065 bits por peso. El paquete ocupa 43,08 GB en disco y esta pensado para el runtime oMLX sobre Apple Silicon.

El contexto declarado es de 984k tokens (heredado del modelo base) y el pipeline es image-text-to-text, por lo que conserva el codificador de vision. Es relevante para quien quiera ejecutar un MoE multimodal de gran contexto en un Mac de gama alta sin renunciar a la cuantizacion agresiva, aunque con las cautelas propias de un modelo modificado y de una libreria poco extendida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con MTP head y codificador de vision |
| Parametros totales | 56.823.261.843 (segun safetensors); el autor lo describe como 35B MoE |
| Parametros activos | 3B (aproximado, segun model card) |
| Longitud de contexto | 984k tokens (modelo base) |
| Tipos de cuantizacion | Mixta: 4 bits/g64 en expertos enrutados (capas 6-33), 6 bits/g64 en bordes y backbone, 8 bits en esqueleto, 6 bits/g32 en tabla n-gram; promedio 6,065 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (10 shards, 3.260 claves), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atencion y capas GDN (probablemente gated delta network o similar), un cabezal MTP (multi-token prediction) y un codificador de vision para entrada image-text-to-text. Esta build concreta no reentrena nada: es una recombinacion a nivel de byte de dos packs de cuantizacion de mlx-community (oQ4e-mtp para los expertos intermedios y oQ6e-mtp para bordes, backbone, esqueleto, tabla n-gram y cabezal MTP), verificada con SHA-256 en las 3.260 claves.

Sobre esa base se aplica la abliteration: se extraen 78 tensores quirurgicos (26 capas, L8-L33, correspondientes a down de expertos fusionados, down de experto compartido y salida de GDN/atencion) del modelo SC117 como vectores rank-2 P3-LoRA en F16 (156 tensores, espectro rank-2 limpio con s3 ≈ 1e-8) y se transplantan mediante recuantizacion que preserva la rejilla: las escalas y sesgos originales se congelan y solo se reseleccionan los codigos como `clip(round((w−b)/s), 0, n_bins)`. Las 156 claves de escala/sesgo quedan identicas byte a byte al origen y las 3.026 claves no quirurgicas identicas al build mix6. No hay RLHF ni DPO documentado en esta build; el entrenamiento original del modelo base no se detalla en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta imagen y texto y produce texto, segun el pipeline image-text-to-text.
- Procesamiento de imagenes: conserva el codificador de vision del modelo base.
- Contexto largo: ventana declarada de 984k tokens, adecuada para documentos extensos o conversaciones muy largas.
- Prediccion multi-token (MTP head): el cabezal MTP puede acelerar la decodificacion especulativa.
- Comportamiento sin rechazo: la abliteration elimina la direccion de rechazo (probado con sonda narrativa), manteniendo precision factica y registro directo segun el autor.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible; la model card no menciona etiquetas think.

## Casos de uso

- Analisis de documentos largos con imagenes: gracias a los 984k tokens de contexto, se puede cargar un informe escaneado completo junto con su transcripcion y pedir resumenes o extraccion de datos sin trocear.
- Asistente local en Apple Silicon: con 23,74 GB residentes usando SSD N-gram Offload en un M5 Max de 128 GB, encaja en un flujo de trabajo de escritorio para prototipado y uso personal sin GPU dedicada.
- Investigacion sobre alineacion y rechazo: al estar abliterated, sirve para estudiar como se comporta un MoE multimodal cuando se suprime la direccion de rechazo, comparandolo con el modelo base.
- Generacion de descripciones de imagenes a escala: el pipeline image-text-to-text permite etiquetar o describir lotes de imagenes en local.
- Evaluacion de cuantizacion mixta: util para medir la perdida de calidad de una build 4/6 bits frente al modelo original en tareas de vision y lenguaje.
- Prototipos de agentes multimodales: el contexto largo y la entrada de imagen permiten mantener estado de una tarea con muchos pasos y capturas intermedias.
- Fine-tuning o experimentacion sobre MLX: al ser safetensors y libreria mlx, se puede inspeccionar y modificar con las herramientas del ecosistema oMLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de fidelidad de la cuantizacion y del transplante: coseno de 0,9943/0,9944 en expertos fusionados de 4 bits frente a los pesos previos a la abliteration, con un desplazamiento mediano de RMS/escala de 0,279 (aproximadamente el 28% de los elementos se mueven un paso de codigo); las familias de 8 bits quedan en coseno ≥ 0,99992. Tambien se indica un tiempo de carga en frio de 15 s.

## Requisitos de hardware

- VRAM/memoria unificada: 42,13 GB estimados con la tabla n-gram en memoria (39,24 GiB); 23,74 GB observados con SSD N-gram Offload activado.
- GPU recomendadas: el autor lo prueba en un Apple M5 Max de 128 GB; en el ecosistema NVIDIA haria falta al menos una A100 80 GB o H100 para mantener la tabla n-gram en memoria, aunque no hay datos oficiales.
- GPU de consumo: no cabe en una RTX 4090 de 24 GB con la tabla n-gram en memoria; con SSD N-gram Offload el consumo observado ronda los 24 GB, justo en el limite, sin datos de rendimiento en esa configuracion.
- Despliegue: requiere oMLX ≥ 0.8.5 con soporte qwen4_moe y Trust Remote Code activado; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reporta una carga en frio de 15 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| umixer/Qwen4-35B-SC117-abliterated-oq4e-mix6-mtp | 56,8B totales / 3B activos | 984k | 4/6 bits mixta | Apache 2.0 | Hugging Face, runtime oMLX |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE / 3B activos | 984k | original (BF16/F16) | Apache 2.0 | Hugging Face |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 35B MoE / 3B activos | 984k | 4 bits | Apache 2.0 | Hugging Face, MLX |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B MoE / 3B activos | 984k | GGUF (varias) | Apache 2.0 | Hugging Face, llama.cpp |

La diferencia principal frente a los packs de mlx-community es la abliteration y la mezcla 4/6 bits; frente al GGUF de SC117, esta build esta pensada para MLX en lugar de llama.cpp. No hay datos de rendimiento comparativo disponibles.

## Limitaciones y advertencias

- Modelo abliterated: la supresion de la direccion de rechazo elimina barreras de seguridad del modelo base; no es apto para despliegues orientados al publico sin filtros externos.
- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan codigo Python incluido en el repositorio, lo que implica un riesgo de seguridad si no se audita.
- Dependencia de oMLX: solo funciona con oMLX ≥ 0.8.5; no hay soporte documentado en vLLM, TGI, llama.cpp u Ollama.
- Cuantizacion agresiva: los expertos en 4 bits pierden precision (coseno 0,9943 frente al original) y pueden degradar tareas sensibles.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factica mas alla de la sonda cualitativa del autor.
- Idiomas soportados no documentados; no se puede garantizar un comportamiento multilingue concreto.
- Repositorio con pocas descargas (53) y sin likes: poca validacion comunitaria.
- El dato de parametros totales de safetensors (56,8B) no coincide con la etiqueta "35B" del modelo base; conviene verificar antes de dimensionar hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/umixer/Qwen4-35B-SC117-abliterated-oq4e-mix6-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack de cuantizacion origen (4 bits): https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Pack de cuantizacion origen (6 bits): https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Fuente de la abliteration: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Cuantizador oQ y runtime oMLX: https://github.com/jundot/omlx
