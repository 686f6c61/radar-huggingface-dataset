# sokrypton/localfold

## Resumen

LocalFold browser weights es un repositorio de pesos exportados y cuantizados para ejecutar predicción de estructura de proteínas directamente en el navegador mediante WebGPU. Lo publica sokrypton (autor conocido en la comunidad de plegamiento de proteínas por ColabFold) como parte del proyecto localfold.org, y no se trata de un modelo único entrenado desde cero, sino de un paquete de cuatro exportaciones derivadas de modelos existentes: AlphaFold 2, AlphaFold 3, Helico y MarinFold.

El problema que resuelve es la fricción de despliegue: en lugar de instalar CUDA, dependencias de Python y descargar checkpoints de varios gigabytes, el repositorio ofrece tensores ya cuantizados (int8, int5 e int4), reorganizados en el layout denso que esperan los shaders y troceados en shards que una página web puede descargar en paralelo. El repositorio completo ocupa 19,0 GB, pero cada componente individual pesa entre 227 MB y 915 MB.

Es relevante porque demuestra una vía práctica de inferencia científica en el cliente sin backend, con manifiestos que fijan el offset en bytes de cada tensor y revisiones inmutables por commit. No es un modelo de lenguaje: no genera texto ni tiene parámetros de conversación, sino que predice estructura tridimensional de proteínas a partir de secuencia (y, en el caso de Helico, de un mapa de contactos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de modelos de plegamiento: AlphaFold 2 (monómero), AlphaFold 3 (tronco + cabeza de difusión + cabeza de confianza), Helico (Protenix v1 condicionado a mapa de contactos) y MarinFold (predictor de contactos Qwen3 de 1,47 B) |
| Parametros totales | no disponible (solo se documenta el tamaño de MarinFold: 1,47 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 con escalas de bloque float16 (af2-monomer); int5 asimétrico por bloque (af3-int5, helico-int5); int5 g32 asimétrico (helico-int5); int4 g32 asimétrico con embedding y lm head en float32 (marinfold-int4) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Mixta por directorio: af3-int5 bajo AlphaFold 3 Model Parameters Terms of Use; af2-monomer bajo CC BY 4.0; helico-int5 y marinfold-int4 bajo Apache-2.0 |
| Formato de pesos | Shards binarios propios para WebGPU con `manifest.json` por directorio (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El repositorio no entrena nada: son exportaciones de inferencia sin estado de optimizador, empaquetadas para WebGPU. Cada directorio contiene un `manifest.json` que nombra cada tensor, su dtype, su shard y su offset en bytes, de modo que la página compila el manifiesto y descarga únicamente los shards necesarios. Los tensores están cuantizados y dispuestos en el layout denso de átomos que leen los shaders.

La composición es heterogénea. `af2-monomer` es una exportación de los parámetros publicados de AlphaFold 2 (modelo 1 PTM) en int8 con escalas de bloque float16, 227 MB. `af3-int5` contiene los parámetros de AlphaFold 3 (tronco, cabeza de difusión y cabeza de confianza) en int5 asimétrico por bloque, 265 MB. `helico-int5` es el checkpoint PyTorch de Helico (Open-Athena) convertido al layout de parámetros de AlphaFold 3 mediante los conversores de af3-any-model y después cuantizado a int5; Protenix v1 condicionado a un mapa de contactos con tabla de contactos en float32, 265 MB. `marinfold-int4` es MarinFold (Open-Athena), un predictor de contactos Qwen3 de 1,47 B, con pesos reordenados como `[in, out]` float32 y cuantizados a int4 g32 asimétrico, manteniendo embedding y lm head en float32, 915 MB.

## Capacidades

- Predicción de estructura de proteínas monoméricas con AlphaFold 2 (modelo 1 PTM).
- Predicción de estructura y confianza con AlphaFold 3: tronco, cabeza de difusión y cabeza de confianza.
- Predicción condicionada a un mapa de contactos de residuos con Helico (Protenix v1).
- Predicción de contactos entre residuos con MarinFold, un Qwen3 de 1,47 B adaptado a la tarea.
- Inferencia en el navegador mediante WebGPU, sin backend ni CUDA.
- Carga selectiva por shards a partir de un manifiesto, con descarga paralela.
- Direccionamiento inmutable por commit: una URL con commit fijo no cambia de contenido.
- No soporta generación de texto, tool calling, agentes, visión, audio ni capacidades multilingües.

## Casos de uso

- Análisis exploratorio de estructura en el navegador: un investigador pega una secuencia y obtiene un primer modelo de AlphaFold 2 en int8 (227 MB) sin instalar nada, útil para cribados rápidos antes de lanzar un job completo en clúster.
- Docencia y divulgación: el paquete permite mostrar en una demo web cómo funciona el plegamiento y la difusión estructural, con pesos que caben en la caché del navegador.
- Predicción de contactos previa: MarinFold (915 MB) puede generar un mapa de contactos que después alimenta a Helico, formando un pipeline de dos etapas ejecutable en cliente.
- Validación de confianza: la cabeza de confianza de AlphaFold 3 en `af3-int5` permite estimar la calidad del modelo generado antes de invertir cómputo en refinamiento.
- Herramientas de escritorio con frontend web: aplicaciones de biología estructural que empaquetan los shards y ofrecen inferencia local sin enviar secuencias a un servidor, relevante para datos sensibles.
- Prototipado de pipelines: usar los manifiestos y las URLs inmutables por commit para construir tests reproducibles de plegamiento, ya que un shard que cambia bajo un manifiesto fijo produciría lecturas en offsets incorrectos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Navegador con soporte de WebGPU (Chrome/Edge actuales; Firefox y Safari con soporte variable según versión y plataforma).
- VRAM estimada: no disponible. El tamaño de los pesos va de 227 MB (af2-monomer) a 915 MB (marinfold-int4); a ello hay que sumar activaciones y buffers de los shaders, no documentados.
- GPU recomendadas: no disponible. Al ejecutarse en WebGPU, depende de la GPU expuesta al navegador; no hay lista de modelos validados.
- Cabe en GPU de consumo: previsiblemente sí para los componentes individuales por tamaño de pesos, pero no hay confirmación oficial ni cifras de memoria pico.
- Opciones de despliegue: exclusivamente vía WebGPU con la librería `localfold` y la página localfold.org; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| LocalFold browser weights (este repo) | No disponible (MarinFold 1,47 B) | No aplica | Mixta por directorio | WebGPU en navegador | Exportaciones cuantizadas, no checkpoints de entrenamiento |
| AlphaFold 2 original (DeepMind) | No disponible | No aplica | CC BY 4.0 | Python/CUDA, ColabFold | Referencia upstream de `af2-monomer` |
| AlphaFold 3 original (DeepMind) | No disponible | No aplica | Terms of Use + Prohibited Use Policy | Python/CUDA | Referencia upstream de `af3-int5` |
| OpenFold3 | No disponible | No aplica | No disponible | Python/CUDA | El autor advierte que `af3-int5` no son los parámetros de OpenFold3 pese al nombre de la carpeta |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no admite instrucciones conversacionales.
- Los pesos son exportaciones de inferencia; no sirven para entrenamiento ni contienen estado de optimizador.
- La licencia es mixta y depende del directorio: `af3-int5` está sujeto a los términos de AlphaFold 3 y a su política de usos prohibidos, con restricciones para uso comercial; es imprescindible leer los términos upstream antes de cualquier uso.
- `af3-int5` contiene parámetros de DeepMind, no de OpenFold3, a pesar de que el nombre de la carpeta pueda inducir a error.
- La cuantización agresiva (int5, int4 g32) puede degradar la precisión estructural respecto a los pesos originales en float32; no se publican métricas de esa degradación.
- El direccionamiento por commit es deliberado: usar `main` en lugar de un SHA fijo puede provocar lecturas de tensores en offsets incorrectos y devolver ruido.
- Dependencia de WebGPU: navegadores o equipos sin soporte no podrán ejecutar los shards.
- Sesgos y riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de predicciones estructurales erróneas sin señal de confianza fiable en todos los componentes.
- No hay información sobre idiomas, límites de longitud de secuencia ni rendimiento medido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sokrypton/localfold
- Aplicación: https://localfold.org
- Código fuente: https://github.com/sokrypton/localfold
- AlphaFold 3 Model Parameters Terms of Use: https://github.com/google-deepmind/alphafold3/blob/main/WEIGHTS_TERMS_OF_USE.md
- Conversores de modelos (af3-any-model): https://github.com/sokrypton/alphafold3
- Helico (Open-Athena): https://github.com/Open-Athena/helico
- MarinFold (Open-Athena): https://github.com/Open-Athena/MarinFold
