# Rin247/Anima-Turbo-Diffusers

## Resumen

Anima-Turbo-Diffusers es un paquete de pesos cuantizados del modelo de difusion texto-a-imagen circlestone-labs/Anima (Anima 1.0 Turbo, pesos v1.1), un modelo destilado de 2.000 millones de parametros orientado a ilustracion y estetica anime. Lo publica el usuario Rin247 bajo el marco de trabajo que denomina MECHA Forge, que empaqueta en un unico repositorio los tres componentes necesarios para la inferencia: el denoiser, el codificador de texto y el VAE. El modelo base esta construido sobre la arquitectura Cosmos y emplea un codificador de texto Qwen3-0.6B junto con el VAE de Qwen-Image.

La relevancia de esta publicacion es practica: ofrece el modelo en cuatro formatos de cuantizacion (FP4, FP8, INT4 e INT8) con todos los componentes incluidos, lo que simplifica el despliegue en entornos con memoria limitada y evita tener que localizar por separado el text encoder y el VAE. Al ser un modelo destilado para muestreo en pocos pasos (8-12 pasos con CFG 1.0), reduce de forma notable el coste computacional por imagen frente a modelos de difusion no destilados.

Conviene senalar que el repositorio no incluye informacion sobre licencia, idiomas soportados ni resultados de benchmarks, y que en el momento de redactar esta ficha no registra descargas ni interacciones en Hugging Face. Se trata, por tanto, de una publicacion reciente y de nicho, cuyo interes principal reside en la cuantizacion y el empaquetado mas que en aportaciones arquitectonicas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen basado en Cosmos (denoiser), con codificador de texto Qwen3-0.6B y VAE de Qwen-Image |
| Parametros totales | 2.000 millones (denoiser, segun model card del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion; no se especifica limite de tokens de prompt) |
| Tipos de cuantizacion | FP4, FP8, INT4, INT8 (weight-only); VAE compartido: FP8 para FP4/FP8 e INT8 para INT4/INT8 |
| Idiomas soportados | No disponible (el codificador de texto es Qwen3-0.6B, multilingue, pero no se declara soporte) |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria diffusers) |
| Tamano del repositorio | 15,8 GB |
| Pasos de muestreo recomendados | 8-12 |
| CFG / guidance scale | 1.0 |
| Resolucion | 512-1536 (pixeles totales) |

## Arquitectura y entrenamiento

El modelo base Anima 1.0 Turbo es un modelo de difusion de 2.000 millones de parametros construido sobre la arquitectura Cosmos. Se distribuye como un modelo destilado, es decir, entrenado para generar imagenes en muy pocos pasos de muestreo (la model card recomienda entre 8 y 12 pasos con CFG 1.0), lo que reduce drasticamente el numero de evaluaciones del denoiser por imagen en comparacion con un modelo de difusion convencional que requiere decenas de pasos. La model card indica que la version v1.1 de los pesos aporta mayor estabilidad y un estilo por defecto mas marcado, a costa de cierta perdida de diversidad en las salidas.

La canalizacion completa combina tres componentes: el denoiser basado en Cosmos, un codificador de texto Qwen3-0.6B que transforma el prompt en embeddings y el VAE de Qwen-Image para decodificar el latente en imagen. Esta publicacion no aporta entrenamiento adicional: es una cuantizacion weight-only del modelo base, empaquetada en MECHA Forge con los tres componentes juntos. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de imagenes texto-a-imagen con estetica anime e ilustracion, con un estilo por defecto fuerte.
- Generacion en pocos pasos (8-12) gracias a la destilacion, con CFG 1.0.
- Soporte de resoluciones variables en el rango de 512 a 1536 pixeles totales.
- Empaquetado de los tres componentes (denoiser, text encoder, VAE) en un unico repositorio para despliegue directo con diffusers.
- Cuatro niveles de cuantizacion para adaptar el consumo de memoria al hardware disponible.
- Capacidad multilingue potencial a traves del codificador Qwen3-0.6B, aunque no se declara soporte oficial de idiomas.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo thinking; es exclusivamente un modelo de generacion de imagen.

## Casos de uso

- Generacion de ilustraciones para publicaciones y redes: con 8-12 pasos y CFG 1.0, el modelo produce imagenes de estilo anime de forma rapida, adecuado para iterar sobre prompts y generar variaciones en lote.
- Prototipado de concept art: artistas y equipos de diseno pueden generar bocetos de personajes o escenarios (la model card incluye ejemplos de escenas de paisaje y retratos) antes de pasar a produccion manual.
- Creacion de assets para videojuegos indie: el estilo anime consistente y el bajo coste por imagen permiten generar retratos de personajes, fondos o elementos de interfaz en volumen.
- Despliegue en hardware de consumo: las variantes FP4 e INT4 reducen el peso del denoiser y permiten ejecutar el modelo en GPUs con memoria limitada, lo que facilita entornos de desarrollo locales.
- Generacion de imagenes en pipelines automatizados: al estar empaquetado con diffusers y safetensors, se integra en scripts y servicios de generacion por lotes sin dependencias externas de componentes.
- Experimentacion en investigacion sobre destilacion y cuantizacion: el repositorio ofrece cuatro formatos del mismo modelo, lo que permite comparar calidad y rendimiento entre FP4, FP8, INT4 e INT8 sobre una misma base.
- Generacion de material editorial tematico: los ejemplos de la model card (estilo portada de revista de moda, escenas cotidianas) muestran su uso para ilustraciones con direccion de arte definida mediante prompts detallados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, el repositorio completo ocupa 15,8 GB, pero el consumo real depende de la variante de cuantizacion cargada y del framework.
- La variante FP4 (denoiser y text encoder en FP4, VAE en FP8) es la opcion de menor huella y la mas adecuada para GPUs con poca memoria; INT4 es la alternativa equivalente en enteros.
- Las variantes FP8 e INT8 requieren mas memoria y estan pensadas para GPUs de gama alta o de centro de datos.
- No se especifican GPUs recomendadas (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Opciones de despliegue: la libreria declarada es diffusers, por lo que el uso previsto es mediante ese ecosistema; no se confirma soporte de vLLM, llama.cpp u Ollama (no aplicables a un modelo de difusion en este formato).
- Latencia y throughput: no disponibles. La recomendacion de 8-12 pasos con CFG 1.0 reduce el coste por imagen frente a modelos no destilados, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a los datos declarados del modelo base.

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Anima-Turbo-Diffusers (esta ficha) | 2.000 M (denoiser) | 512-1536 pixeles totales | No disponible | Hugging Face (diffusers, safetensors) |
| circlestone-labs/Anima (modelo base) | 2.000 M (denoiser) | No disponible | No disponible | Hugging Face |
| Alternativas de difusion texto-a-imagen de tamano similar | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card advierte de que el estilo por defecto es fuerte y que la estabilidad de la version v1.1 se logra a costa de menor diversidad en las salidas.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido; debe consultarse con el autor antes de cualquier despliegue en produccion.
- No se declaran idiomas soportados; el comportamiento multilingue depende del codificador Qwen3-0.6B y no esta garantizado.
- No hay informacion sobre sesgos del dataset de entrenamiento ni sobre filtros de seguridad o contenido.
- Al ser un modelo de difusion, no genera texto ni razona; no debe evaluarse con metricas de LLM.
- El repositorio no registra descargas ni interacciones, por lo que no existe validacion comunitaria del empaquetado ni de la calidad de las cuantizaciones.
- La cuantizacion weight-only puede degradar la calidad de imagen respecto a los pesos originales; no se aportan comparaciones de fidelidad.
- No se dispone de informacion sobre el proceso de cuantizacion (herramientas, calibracion, perdida medida).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Rin247/Anima-Turbo-Diffusers
- Modelo base: https://huggingface.co/circlestone-labs/Anima
