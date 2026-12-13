# torpedo2003/SAD

## Resumen

SAD (Sample-Aligned Decoders) es una coleccion de decodificadores de reemplazo directo (drop-in) para modelos generativos latentes, publicada por Yu Lei y colaboradores del Institute of Computing Technology de la Chinese Academy of Sciences, la University of Chinese Academy of Sciences y la Tsinghua University. No es un modelo generativo completo, sino un conjunto de pesos que sustituyen unicamente el decodificador (`decoder.*` y `post_quant_conv.*`) del autoencoder original, manteniendo intactos el codificador, el espacio latente y el generador.

El problema que resuelve es la perdida de fidelidad en la reconstruccion final de las imagenes generadas en el espacio latente: el decodificador original del VAE impone un cuello de botella que limita la calidad visual. SAD afina ese decodificador sobre los latentes reales de un generador concreto (DiT-XL/2, SiT-XL/2, LightningDiT, REPA-E o PixArt-α), de modo que la reconstruccion se alinea con la distribucion de muestras que el generador produce realmente, sin incrementar el coste de inferencia.

El repositorio, de 1,5 GB y licencia MIT, contiene ocho ficheros safetensors correspondientes a distintas combinaciones de generador, tokenizer y sampler. Cada decodificador se entrena en unos 2.000 pasos, aproximadamente una hora de GPU, lo que lo convierte en una intervencion de bajo coste para mejorar la calidad de imagen en pipelines de difusion ya existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de autoencoder latente (VAE) afinado con SAD sobre latentes de un generador de difusion |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SAD no define una arquitectura nueva: reutiliza el decodificador del autoencoder del pipeline correspondiente (SD-VAE ft-EMA, VA-VAE o E2E-VAE) y lo afina sobre los latentes que produce un generador y un sampler concretos. El codificador y el espacio latente permanecen congelados, por lo que el coste de inferencia no cambia respecto al pipeline original.

El entrenamiento combina una discrepancia GAN calculada en el espacio de DINOv2 (con lambda = 0,05 en ImageNet y 0,01 para PixArt-α) o una perdida MMD (con lambda = 1), junto con un ancla L1 sobre el codificador. Cada decodificador se entrena durante 2.000 pasos, lo que equivale aproximadamente a una hora en una sola GPU. Los ficheros publicados cubren DiT-XL/2 con DDPM de 250 pasos y cfg 1,5, DiT-XL/2 con DPM-Solver++ de 50 pasos, SiT-XL/2 + REPA con SDE de 250 pasos, LightningDiT-XL con VA-VAE, REPA-E (SiT-XL/1) con E2E-VAE y PixArt-α a 256 px con 20 pasos y guidance 4,5. Existe ademas una guia de entrenamiento para generar decodificadores para otros generadores.

## Capacidades

- Reconstruccion de imagen a partir de latentes: sustituye el decodificador del VAE para producir la imagen final en pipelines de difusion latente.
- Mejora de fidelidad visual alineando la decodificacion con la distribucion real de muestras del generador.
- Compatibilidad drop-in con `diffusers` (DiTPipeline y otros) mediante `load_sad_decoder` o carga directa con `safetensors`.
- Soporte de multiples generadores: DiT-XL/2, SiT-XL/2 + REPA, LightningDiT-XL, REPA-E y PixArt-α.
- Soporte de multiples samplers: DDPM de 250 pasos, DPM-Solver++ de 50 pasos, SDE de 250 pasos y recetas oficiales.
- Integracion con las bases de codigo de LightningDiT y REPA-E para los decodificadores VA-VAE y E2E-VAE.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues: es un componente de vision puro.

## Casos de uso

- Mejora de pipelines de difusion existentes: cargar el decodificador SAD correspondiente al generador y sampler en uso para obtener imagenes finales de mayor fidelidad sin cambiar el modelo ni el coste de inferencia.
- Investigacion en generacion latente: comparar la reconstruccion del decodificador original frente al afinado con SAD para estudiar el impacto del decodificador en la calidad percibida.
- Produccion con DiT-XL/2: sustituir el decodificador en un `DiTPipeline` de `diffusers` para servir imagenes de 256 px con DDPM de 250 pasos o DPM-Solver++ de 50 pasos.
- Integracion en LightningDiT o REPA-E: cargar los decodificadores VA-VAE o E2E-VAE en sus clases de autoencoder para mejorar la salida de esos frameworks.
- Experimentacion con PixArt-α: aplicar el decodificador afinado para 20 pasos y guidance 4,5 y evaluar la mejora en un pipeline de texto a imagen de 256 px.
- Entrenamiento de decodificadores propios: usar la guia de entrenamiento del repositorio para afinar un decodificador SAD sobre los latentes de un generador nuevo en aproximadamente una hora de GPU.
- Evaluacion comparativa de decodificadores: usar las variantes GAN y MMD sobre el mismo generador para medir diferencias de calidad en estudios academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un decodificador de VAE, el consumo es una fraccion del pipeline completo y depende del generador que lo acompania.
- GPU recomendadas: no especificadas por el autor; el entrenamiento de cada decodificador requiere aproximadamente una hora en una sola GPU.
- Cabe en GPU de consumo: previsiblemente si, ya que el decodificador es un componente del VAE y no el modelo generativo completo; el autor no publica cifras concretas.
- Opciones de despliegue: `diffusers` (via `DiTPipeline` y `load_sad_decoder`), carga directa con `huggingface_hub` y `safetensors`, y las bases de codigo LightningDiT y REPA-E.
- Latencia y throughput: no disponibles; el autor afirma que el coste de inferencia no cambia respecto al pipeline original.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAD (este modelo) | Decodificador VAE afinado | no disponible | no aplica | MIT | Hugging Face, GitHub |
| SD-VAE (ft-EMA) original | Decodificador VAE | no disponible | no aplica | no disponible | Incluido en pipelines de `diffusers` |
| VA-VAE | Decodificador VAE | no disponible | no aplica | no disponible | Repositorio LightningDiT |
| E2E-VAE | Decodificador VAE | no disponible | no aplica | no disponible | Repositorio REPA-E |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Cada decodificador esta entrenado para un generador y un sampler concretos; usar un fichero con un pipeline distinto puede degradar la calidad en lugar de mejorarla.
- Los decodificadores VA-VAE y E2E-VAE no son modelos de `diffusers` y requieren las bases de codigo de LightningDiT o REPA-E.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.
- No se han publicado benchmarks en la informacion disponible, lo que impide cuantificar la mejora frente al decodificador original.
- El modelo no procesa texto ni tiene capacidades linguisticas, de tool calling o de agentes.
- La licencia MIT permite uso comercial, pero el autor no documenta restricciones adicionales ni garantias de idoneidad para produccion.
- Al ser un componente de investigacion reciente (arXiv 2611.22458), la estabilidad de la API y del paquete `sad` no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/torpedo2003/SAD
- Paper: https://arxiv.org/abs/2611.22458
- Project page: https://torpedo2003.github.io/SAD/
- Codigo: https://github.com/torpedo2003/SAD
- Guia de entrenamiento: https://github.com/torpedo2003/SAD/tree/main/training
- LightningDiT: https://github.com/hustvl/LightningDiT
- REPA-E: https://github.com/End2End-Diffusion/REPA-E
