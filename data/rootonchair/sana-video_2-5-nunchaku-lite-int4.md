# rootonchair/SANA-Video_2.5-nunchaku-lite-int4

## Resumen

SANA-Video 2.5 Nunchaku Lite INT4 es una version cuantizada a 4 bits del transformer de SANA-Video 2.5, un modelo de generacion de video a partir de texto que ademas produce audio estereo sincronizado. El modelo original, de 16,9B de parametros, lo desarrolla Efficient-Large-Model (NVIDIA Labs) y genera video a 1344x768; esta cuantizacion la publica el usuario rootonchair bajo licencia Apache 2.0.

La contribucion principal de este repositorio es reducir el transformer de 33,9 GB a 10,0 GB mediante SVDQuant en INT4, sin datos de calibracion (weight-span smoothing, una rama low-rank de rango 32 y grupos INT4 de tamano 64). Incluye tanto el modelo base (30 pasos con CFG) como el modelo few-step (8 o 4 pasos sin CFG), y variantes con rotacion Hadamard.

Es relevante porque hace viable la inferencia de un modelo de video-audio de 16,9B en GPUs con menos memoria, aunque con dos restricciones importantes: los checkpoints solo cargan con nunchaku-lite (no con Diffusers, que no tiene clase SANA-Video 2.5) y la subida de algunas carpetas estaba todavia en curso en el momento de la publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para video (SANA-Video 2.5), cuantizado con SVDQuant |
| Parametros totales | 16,9B (modelo base completo); solo el transformer esta cuantizado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (SVDQuant, grupos de 64, rama low-rank de rango 32); variante NVFP4 separada para GPUs Blackwell |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cargados mediante manifiesto de nunchaku-lite) |

## Arquitectura y entrenamiento

El modelo es SANA-Video 2.5, un transformer de difusion para generacion de video a partir de texto con audio estereo sincronizado, capaz de producir clips a 1344x768. El modelo base tiene 16,9B de parametros. En este repositorio solo se cuantiza el transformer; el codificador de texto y los dos VAE se descargan de sus repositorios originales en el primer uso.

La cuantizacion emplea SVDQuant mediante nunchaku-lite: se aplica weight-span smoothing, se anade una rama low-rank de rango 32 para absorber el error de cuantizacion y se usan grupos INT4 de 64 elementos. El proceso no requiere datos de calibracion. Se ofrecen cuatro variantes: base INT4 (30 pasos con CFG), base INT4 con rotacion Hadamard, few-step INT4 (8 o 4 pasos sin CFG) y few-step INT4 con Hadamard. No se dispone de informacion sobre los datos de entrenamiento del modelo original (numero de tokens, composicion del dataset, si hubo RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de video a partir de texto a resolucion 1344x768.
- Generacion de audio estereo sincronizado con el video (text-to-audio-video).
- Soporte de prompts estructurados con campos como `integrated_multimodal_description`, `overall_soundscape` y `non_diegetic_music`, con marcado de dialogos por idioma.
- Modo few-step: generacion en 8 o 4 pasos sin classifier-free guidance, frente a los 30 pasos con CFG del modelo base.
- Variantes con rotacion Hadamard para mejorar la calidad tras la cuantizacion.
- Idiomas de los prompts: ingles y chino.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Prototipado de anuncios con audio: generar clips cortos con locucion en ingles o chino y musica de fondo usando el prompt estructurado, aprovechando la generacion conjunta de video y audio sincronizado.
- Iteracion rapida en preproduccion audiovisual: usar la variante few-step (8 pasos sin CFG) para explorar guiones y encuadres antes de pasar a la variante base de 30 pasos con mayor calidad.
- Despliegue en GPUs de gama media: la reduccion del transformer de 33,9 GB a 10,0 GB permite ejecutar el modelo en tarjetas donde la version bf16 no cabria, segun el presupuesto de VRAM disponible.
- Investigacion sobre cuantizacion de modelos de difusion: el repositorio facilita comparar bf16, INT4 e INT4 con Hadamard con el mismo prompt y semilla, con clips de ejemplo lado a lado.
- Generacion de contenido multilingue: crear videos con dialogos en ingles o chino mediante las etiquetas de dialogo del prompt estructurado.
- Experimentos de investigacion GPU Blackwell: este repositorio INT4 sirve de referencia, y el autor indica que la variante NVFP4 es mas rapida en esas GPUs.
- Integracion en pipelines de difusion personalizados: el ejemplo en Python muestra como sustituir `SanaVideo25` por el transformer cuantizado usando los samplers propios de SANA bajo `torch.autocast` en bfloat16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta comparaciones cualitativas mediante clips de ejemplo con la misma semilla y prompt en versiones bf16, INT4 e INT4 con Hadamard. Tampoco se indican metricas de latencia o throughput medidas.

## Requisitos de hardware

- VRAM estimada para el transformer: 10,0 GB en INT4, frente a 33,9 GB en bf16. Hay que sumar la memoria del codificador de texto y de los dos VAE, que no estan cuantizados; sus tamanos no se detallan en la informacion disponible.
- GPUs recomendadas: no se especifica un modelo concreto; el autor menciona que en GPUs Blackwell es mas rapida la variante NVFP4 de este mismo autor.
- GPU de consumo: no se confirma compatibilidad con tarjetas consumer concretas en la informacion disponible, aunque el recorte a 10,0 GB del transformer amplia el rango de GPUs viables.
- Despliegue: requiere el repositorio SANA (instalacion desde GitHub) y nunchaku-lite instalado desde Git (`pip install "nunchaku-lite @ git+https://github.com/rootonchair/nunchaku-lite@main" kernels`). La version 0.6.1 de PyPI de nunchaku-lite no ejecuta este modelo. No es compatible con Diffusers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SANA-Video_2.5-nunchaku-lite-int4 (este) | 16,9B (transformer INT4, 10,0 GB) | no disponible | safetensors + nunchaku-lite | Apache 2.0 | Solo transformer cuantizado; carga solo con nunchaku-lite |
| Efficient-Large-Model/SANA-Video_2.5 (base) | 16,9B | no disponible | safetensors (bf16, transformer 33,9 GB) | Apache 2.0 | Modelo original en precision completa |
| rootonchair/SANA-Video_2.5-nunchaku-lite-nvfp4 | 16,9B (cuantizado NVFP4) | no disponible | safetensors + nunchaku-lite | Apache 2.0 | Misma cuantizacion en NVFP4, mas rapida en GPUs Blackwell |

No se dispone en la informacion proporcionada de comparativas con otros modelos de texto-a-video de la misma categoria.

## Limitaciones y advertencias

- Carga restringida: los checkpoints solo funcionan con nunchaku-lite; Diffusers no dispone de clase SANA-Video 2.5. Las variantes Hadamard tambien exigen nunchaku-lite porque ningun otro cargador aplica su rotacion.
- Subida incompleta: segun la model card, en el momento de la publicacion aun faltaban por subir la raiz, `hadamard/`, `fewstep/` y `fewstep-hadamard/`, lo que puede afectar a la disponibilidad real de los archivos.
- Requiere instalar nunchaku-lite desde GitHub; la version 0.6.1 de PyPI no funciona con este modelo.
- Solo se cuantiza el transformer: el codificador de texto y ambos VAE se descargan aparte y mantienen su precision original, con el coste de memoria correspondiente.
- La cuantizacion INT4 puede degradar la calidad frente a bf16; el autor publica clips comparativos para evaluarlo.
- Idiomas limitados a ingles y chino en los prompts.
- Riesgo de contenido generado sinteticamente: los ejemplos del repositorio son enteramente generados por IA, con video y audio.
- Sesgos conocidos del modelo base: no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las licencias y terminos de los componentes descargados por separado (codificador de texto y VAE).
- No hay benchmarks publicados que respalden el rendimiento cuantitativo de la version INT4.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rootonchair/SANA-Video_2.5-nunchaku-lite-int4
- Modelo base: https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5
- Variante NVFP4 para GPUs Blackwell: https://huggingface.co/rootonchair/SANA-Video_2.5-nunchaku-lite-nvfp4
- Repositorio SANA (NVlabs): https://github.com/NVlabs/Sana
- Repositorio nunchaku-lite: https://github.com/rootonchair/nunchaku-lite
