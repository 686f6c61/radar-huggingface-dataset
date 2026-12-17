# Vortexal2/flux-3-klein-moe

## Resumen

FLUX 3 Image Klein MoE es un experimento de prueba de concepto desarrollado por el usuario Vortexal2 que adapta el modelo de generacion de imagenes FLUX 3 Image Klein de Black Forest Labs mediante una capa de mezcla de expertos (MoE). El repositorio no contiene el modelo completo, sino unicamente los pesos de los expertos (212 MB), que se aplican sobre el modelo base original.

La innovacion consiste en un router basado en el numero de paso de denoising: en cada paso, se elige entre el bloque transformer original y un pequeno experto construido a partir de los propios pesos de ese bloque. Los expertos sustituyen el 7,8 % de los pasos de bloque, sin reordenar tokens. Segun la model card, el resultado es una ligera mejora en velocidad (17,9 s frente a 19,1 s por imagen a 1024x1024 con 16 pasos) y en algunas metricas de calidad (ImageReward 1,260 frente a 1,250; GenEval 0,896 frente a 0,854), con un ligero descenso en DPG (0,922 frente a 0,928).

Es relevante como ejemplo de investigacion abierta sobre eficiencia en modelos de difusion, aunque se trata de un proyecto no oficial, sin afiliacion con Black Forest Labs y con licencia no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion text-to-image basado en transformer, con capa MoE de prueba de concepto sobre FLUX 3 Image Klein |
| Parametros totales | no disponible (el repo solo contiene 212 MB de pesos de expertos; el modelo base no esta incluido) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | FLUX Kommunity License (uso no comercial) |
| Formato de pesos | no disponible (repo PyTorch, 0,2 GB) |

## Arquitectura y entrenamiento

El sistema parte del modelo base FLUX 3 Image Klein, un modelo de difusion text-to-image de Black Forest Labs. Sobre el se anade un mecanismo MoE en el que, en cada paso de denoising, un router decide entre ejecutar el bloque transformer original o un pequeno experto derivado de los propios pesos de ese bloque. El router es el propio numero de paso, por lo que no se reordenan tokens ni se requiere un modulo de enrutamiento aprendido adicional. Los expertos reemplazan el 7,8 % de los pasos de bloque; el resto del modelo permanece intacto.

No se dispone de informacion sobre el proceso de entrenamiento de los expertos (numero de tokens, datos utilizados, si hubo ajuste fino o destilacion) ni sobre innovaciones adicionales como decodificacion especulativa o atencion lineal. La model card indica que es un proyecto de investigacion no oficial y que Black Forest Labs no esta afiliado ni ha respaldado el trabajo.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) mediante el modelo base FLUX 3 Image Klein.
- Mejora de eficiencia computacional en el proceso de denoising gracias a la sustitucion selectiva de bloques por expertos.
- Mantiene las capacidades del modelo base en cuanto a fidelidad de prompt y calidad de imagen, con mejoras reportadas en ImageReward y GenEval.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni multilingues mas alla de las inherentes al modelo base.
- No se especifican modos especiales como thinking mode.

## Casos de uso

- Investigacion en eficiencia de modelos de difusion: el proyecto sirve como referencia para estudiar como sustituir bloques transformer por expertos ligeros sin reentrenar el modelo completo, reduciendo el coste por paso de denoising.
- Generacion de imagenes en entornos de prototipado: al requerir solo 212 MB adicionales sobre el modelo base, permite experimentar con variantes MoE en equipos con recursos limitados una vez descargado el modelo original.
- Evaluacion comparativa de arquitecturas MoE en difusion: los datos de la model card (ImageReward, GenEval, DPG) permiten reproducir experimentos con 60 prompts y semillas fijas para validar el enfoque.
- Docencia y divulgacion: ejemplo practico de como construir un router basado en el numero de paso y derivar expertos a partir de pesos existentes, util en cursos de arquitecturas generativas.
- Benchmarking de hardware: las mediciones en NVIDIA DGX Spark (17,9 s por imagen a 1024x1024 con 16 pasos) sirven para comparar rendimiento de inferencia en distintos aceleradores.
- Base para futuras extensiones: el codigo de generacion incluido en el repo puede adaptarse para probar otros criterios de enrutamiento o combinaciones de expertos en modelos de difusion.

## Benchmarks y rendimiento

| Metrica | Original | MoE |
|---|---|---|
| Tiempo por imagen (1024², 16 pasos) | 19,1 s | 17,9 s |
| ImageReward | 1,250 | 1,260 |
| GenEval | 0,854 | 0,896 |
| DPG | 0,928 | 0,922 |

Las mediciones se realizaron con ambos modelos de forma consecutiva sobre los mismos 60 prompts y las mismas semillas, en una NVIDIA DGX Spark, segun la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base FLUX 3 Image Klein, cuyos requisitos no se detallan.
- GPU recomendadas: no se especifican; la unica referencia es una NVIDIA DGX Spark utilizada para las mediciones de la model card.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: el repo proporciona un script `generate.py` que requiere el modelo base descargado con `hf download` y el codigo de referencia de Black Forest Labs instalado via pip (`pip install -e git+https://github.com/black-forest-labs/flux-3-image-klein#egg=flux3`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 17,9 s por imagen a 1024x1024 con 16 pasos en NVIDIA DGX Spark (frente a 19,1 s del original).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX 3 Image Klein MoE (este) | no disponible (212 MB de expertos) | no disponible | ImageReward 1,260; GenEval 0,896; DPG 0,922 | FLUX Kommunity License (no comercial) | Hugging Face, repo PyTorch |
| FLUX 3 Image Klein (original) | no disponible | no disponible | ImageReward 1,250; GenEval 0,854; DPG 0,928 | FLUX Kommunity License (no comercial) | Hugging Face, black-forest-labs |
| Otros modelos MoE de difusion | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al modelo base original, con los datos de la tabla de benchmarks. No se dispone de informacion sobre alternativas MoE comparables en la misma categoria.

## Limitaciones y advertencias

- Proyecto de prueba de concepto no oficial: Black Forest Labs no esta afiliado ni ha respaldado el trabajo, segun la propia model card.
- Licencia FLUX Kommunity License: restringe el uso a fines no comerciales; cualquier uso comercial requiere revisar LICENSE.md y NOTICE.md.
- El repositorio no contiene el modelo completo: solo los pesos de los expertos (212 MB); es imprescindible descargar el modelo base FLUX 3 Image Klein y el codigo de referencia de BFL para ejecutarlo.
- La mejora en DPG es negativa (0,922 frente a 0,928), por lo que no todas las metricas mejoran.
- Las mediciones se limitan a 60 prompts y a un unico hardware (NVIDIA DGX Spark); no hay validacion independiente publicada.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma o contexto.
- Al ser un adapter sobre un modelo base, hereda las limitaciones y restricciones del modelo FLUX 3 Image Klein original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vortexal2/flux-3-klein-moe
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein
- Codigo de referencia de Black Forest Labs: https://github.com/black-forest-labs/flux-3-image-klein
