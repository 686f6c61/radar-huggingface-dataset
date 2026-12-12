# snupilab/ActionDiT-Asymmetric-MMDiT-4B-FM-Pretrained-100k-seed0

## Resumen

ActionDiT-Asymmetric-MMDiT-4B-FM-Pretrained-100k-seed0 es un modelo de difusion para acciones (Diffusion Transformer, DiT) orientado a robotica, desarrollado por el laboratorio snupilab y publicado en Hugging Face bajo el pipeline `robotics`. Forma parte de la familia ActionDiT y del proyecto REP4ACT, y su nombre indica una variante asimetrica de un backbone multimodal DiT (MMDiT) con aproximadamente 4B de parametros nominales, preentrenado sobre 100.000 muestras y con la semilla 0. El checkpoint real en safetensors contiene 5.840.181.793 parametros y ocupa 19,7 GB en el repositorio.

El modelo no es un LLM de proposito general ni un modelo de vision-lenguaje clasico: es un componente de politica para control robotico que genera secuencias de acciones mediante difusion, condicionado por observaciones y probablemente por instrucciones de lenguaje, siguiendo el paradigma de los Diffusion Policy Transformers. Resuelve el problema de producir trayectorias de accion multimodales y estables en tareas de manipulacion, un enfoque que ha demostrado mejoras frente a politicas deterministas en entornos con ambiguedad.

Es relevante ahora porque consolida la tendencia de aplicar arquitecturas DiT y MMDiT (originalmente de generacion de imagen) al aprendizaje por imitacion en robotica, con preentrenamiento a escala de 100k trayectorias y publicacion de checkpoints para fine-tuning. La informacion publica disponible es muy limitada: no hay model card detallada, benchmarks ni licencia declarada, y el acceso esta restringido en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) asimetrico con backbone MMDiT |
| Parametros totales | 5.840.181.793 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El nombre del checkpoint sugiere una arquitectura MMDiT (Multimodal Diffusion Transformer) con atencion conjunta entre modalidades, empleada aqui como generador de acciones en lugar de imagenes. El termino "asymmetric" indica que las ramas de observacion y de accion no tienen la misma profundidad ni ancho, un patron habitual para reducir coste computacional cuando la modalidad condicionante (vision/lenguaje) y la generada (acciones) tienen dimensionalidades muy distintas. El sufijo "4B" corresponde al tamano nominal del modelo, mientras que el recuento real de parametros en safetensors es de 5,84B, probablemente por incluir cabezas, embeddings y modulos auxiliares.

El preentrenamiento se realizo sobre 100.000 muestras ("100k"), presumiblemente trayectorias o episodios de robot, con la semilla 0 como identificador de reproducibilidad. No se dispone de informacion sobre el numero de tokens, la composicion del dataset, el uso de RLHF/DPO ni sobre innovaciones como decodificacion especulativa o atencion lineal. Tampoco se documenta si el condicionamiento incluye lenguaje natural ademas de observaciones visuales y propioceptivas.

## Capacidades

- Generacion de secuencias de acciones robotica mediante difusion, adecuada para control continuo de manipuladores.
- Condicionamiento multimodal probable (observaciones visuales y estado propioceptivo; lenguaje no confirmado).
- Preentrenamiento a escala de 100k muestras, pensado como base para fine-tuning en tareas concretas.
- Integracion con el ecosistema REP4ACT y con el pipeline `robotics` de Hugging Face.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como LLM; su rol es de politica de bajo nivel.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (thinking mode, vision, audio): vision probable como entrada; resto no disponible.

## Casos de uso

- Fine-tuning para manipulacion robotica en laboratorio: partir del checkpoint preentrenado y ajustar con demostraciones propias para tareas de pick-and-place, apilado o ensamblaje, aprovechando que ya ha visto 100k muestras.
- Politica base para investigacion en aprendizaje por imitacion: usar el modelo como referencia para comparar Diffusion Policy frente a politicas deterministas o basadas en transformers autoregresivos.
- Generacion de trayectorias multimodales: en tareas con ambiguedad (varios caminos validos para alcanzar un objeto), la difusion produce distribuciones de accion mas ricas que una regresion directa.
- Simulacion y evaluacion en entornos como MuJoCo, Isaac Sim o RoboSuite: desplegar el modelo como controlador y medir tasas de exito antes de transferir a hardware real.
- Reproduccion de experimentos: la semilla 0 en el nombre facilita replicar el preentrenamiento y comparar variantes (distintas semillas o tamanos) dentro de la familia ActionDiT.
- Base para destilacion o cuantizacion: al ser un DiT de ~5,8B, puede servir para estudiar tecnicas de compresion en politicas de difusion antes de desplegar en robots con computo limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 12-14 GB solo para pesos, mas activaciones y buffers de difusion; reservar 16-24 GB para comodidad.
- VRAM en fp32: aproximadamente 24 GB solo para pesos.
- Cuantizacion a 8 bits: alrededor de 6-7 GB de pesos; a 4 bits, en torno a 3-4 GB, aunque no se documentan formatos soportados.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y fine-tuning; RTX 4090 (24 GB) viable para inferencia en bf16 y fine-tuning con tecnicas de memoria eficiente.
- GPU de consumo: cabe en RTX 3090/4090 y, con cuantizacion, potencialmente en GPUs de 8-12 GB, aunque el bucle de difusion anade latencia.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo de robotica, el despliegue tipico seria via PyTorch y el codigo de REP4ACT o de la familia ActionDiT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ActionDiT-Asymmetric-MMDiT-4B (este) | 5,84B | no disponible | DiT de difusion para acciones | no disponible | Gated en HF |
| Diffusion Policy (Chi et al.) | ~decenas de M | no aplica | CNN/transformer de difusion para acciones | codigo abierto (MIT en repo original) | Repos publicos |
| Octo | ~27M (small) / ~93M (base) | no disponible | Transformer de politica generalista | abierta (Apache 2.0 en repo) | HF y GitHub |
| pi0 (Physical Intelligence) | ~3B | no disponible | VLA basado en flow matching | no disponible | Parcialmente publico |

La comparacion es orientativa: no hay benchmarks publicos de este checkpoint que permitan contrastar tasas de exito con las alternativas.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan datos de entrenamiento, licencia, sesgos ni limitaciones oficiales.
- Licencia no disponible: no puede asumirse uso comercial; es imprescindible contactar con snupilab antes de cualquier despliegue productivo.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion a la reproducibilidad.
- Riesgo de sobreajuste al dataset de 100k muestras: sin informacion sobre diversidad de tareas, entornos y morfologias, la generalizacion es incierta.
- Sin datos de benchmarks: imposible evaluar su rendimiento frente a alternativas sin ejecutar experimentos propios.
- Desconocimiento de la interfaz de inferencia: no se especifica el formato de observaciones, acciones ni el scheduler de difusion, lo que puede exigir ingenieria inversa del codigo asociado.
- Modelo de robotica, no de lenguaje: no debe emplearse para generacion de texto, codigo o tareas de proposito general.
- Posibles sesgos derivados del hardware y los entornos de recogida de datos (camaras, brazos, laboratorios concretos), no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/snupilab/ActionDiT-Asymmetric-MMDiT-4B-FM-Pretrained-100k-seed0
- Perfil del autor: https://huggingface.co/snupilab
- Paper de Diffusion Policy (referencia conceptual): https://arxiv.org/abs/2303.04137
- Paper de DiT (arquitectura base): https://arxiv.org/abs/2212.09748
- Paper de MMDiT / SD3 (backbone multimodal): https://arxiv.org/abs/2403.03206
- Repositorio de Diffusion Policy: https://github.com/real-stanford/diffusion_policy
