# zhihefang/LUVE

## Resumen

LUVE (Latent-Cascaded Ultra-High-Resolution Video Generation with Dual Frequency Experts) es un conjunto de checkpoints de inferencia para generación de vídeo texto-a-vídeo en resoluciones ultra altas (2K y 4K), publicado por el autor zhihefang y asociado al artículo arXiv 2602.11564 (ICML 2026), con código en el repositorio NJU-PCALab/LUVE. El modelo se construye como un fine-tune sobre Wan2.1-T2V-1.3B de Wan-AI, cuyo generador de baja resolución, codificador de texto T5, tokenizador y VAE se requieren por separado y no se incluyen en estos checkpoints.

La propuesta técnica es una cascada latente: primero se genera un vídeo latente de baja resolución (720x1280, 49 fotogramas a 15 FPS), después se reescala con un upsampler de latentes de vídeo entrenado (VLU) y finalmente se refina con un módulo de refinado de contenido de alta resolución (HCR) que incorpora dos expertos en frecuencia seleccionados según el timestep del scheduler. El resultado son salidas de 1472x2560 (perfil 2K) y 2176x3840 (perfil 4K).

Es relevante porque aborda uno de los cuellos de botella prácticos de la generación de vídeo difusión —escalar a 2K/4K sin reentrenar un modelo gigante desde cero— mediante un diseño de cascada con enrutado por frecuencia y un runtime específico (LUVE inference 0.3.0), bajo licencia CC-BY-4.0. El repositorio ocupa 6.5 GB e incluye los pesos en safetensors de los perfiles 2K y 4K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión texto-a-vídeo en cascada latente sobre Wan2.1-T2V-1.3B, con upsampler de latentes (VLU) y refinador HCR con dos expertos en frecuencia (atención de baja frecuencia y FFN de alta frecuencia) |
| Parametros totales | No disponible (el checkpoint base Wan2.1-T2V-1.3B tiene 1.3B; el total de LUVE con HCR, ambos expertos y VLU no se detalla) |
| Parametros activos | No aplica de forma estándar: enrutado por timestep entre un experto de atención y un experto FFN, no MoE clásico con top-k por token |
| Longitud de contexto | No disponible (condicionado por el codificador de texto T5 umt5-xxl del modelo base Wan2.1) |
| Tipos de cuantizacion | No disponible; el runtime requiere GPU CUDA con soporte BF16 |
| Idiomas soportados | No disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (un `model.safetensors` por resolución, con namespaces `hcr.` y `vlu.`) |

## Arquitectura y entrenamiento

LUVE sigue un esquema de generación de vídeo por difusión en cascada latente. La primera etapa reutiliza el generador de baja resolución de Wan2.1-T2V-1.3B para producir un latente de vídeo a 720x1280 con 49 fotogramas a 15 FPS en 50 pasos. A continuación, un upsampler de latentes de vídeo (VLU), entrenado específicamente para esta tarea, amplía el latente, y un módulo de refinado de contenido de alta resolución (HCR) lo refina en 50 pasos de scheduler con un prefijo de 5 pasos omitidos. El HCR y el VLU conviven en el mismo checkpoint: los tensores del refinador usan el prefijo `hcr.` y los del upsampler el prefijo `vlu.`.

La innovación técnica destacada es el uso de dos expertos en frecuencia. El modelo nativo aplica filtrado de frecuencia mediante FFT sobre las activaciones y selecciona el experto de atención de baja frecuencia cuando el timestep original del scheduler cumple `t >= 875`, y el experto FFN de alta frecuencia cuando `t < 875`, en una escala de entrenamiento de 1000 pasos. El enrutado se realiza antes de convertir el timestep a BF16. Ambos expertos están integrados en el checkpoint, por lo que no requieren ficheros LoRA separados. No se aportan en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset, ni uso de RLHF o DPO.

## Capacidades

- Generación de vídeo texto-a-vídeo en resolución ultra alta: perfiles nativos 2K (1472x2560) y 4K (2176x3840), con 49 fotogramas a 15 FPS.
- Generación en cascada: produce primero un latente de baja resolución (720x1280) y lo amplía y refina con VLU y HCR.
- Refinado guiado por frecuencia: enrutado temporal entre atención de baja frecuencia y FFN de alta frecuencia según el timestep.
- Ejecución con CFG 5 y semilla 0 en los ajustes por defecto documentados.
- Compatibilidad con los componentes originales de Wan2.1-T2V-1.3B (generador de baja resolución, T5 umt5-xxl, tokenizador y VAE), que deben descargarse aparte.
- Interfaz de línea de comandos `luve-generate` para ejecutar la inferencia sobre GPU CUDA local.
- No se documentan capacidades de tool calling, agentes, visión, audio, matemáticas o razonamiento multi-paso; es un modelo estrictamente de generación de vídeo.

## Casos de uso

- Producción de material audiovisual 4K: LUVE permite obtener clips de 2176x3840 y 49 fotogramas sin un modelo de difusión entrenado a esa resolución, usando la cascada VLU + HCR sobre el latente de 720x1280 generado por Wan2.1-T2V-1.3B.
- Fondos y planos cinematográficos para edición profesional: los perfiles 2K (1472x2560) y 4K encajan con flujos de postproducción que exigen material de alta resolución a 15 FPS para planos cortos de unos 3,3 segundos.
- Prototipado de vídeo en investigación sobre difusión: el diseño con expertos en frecuencia y enrutado por timestep (`t >= 875` y `t < 875`) sirve como referencia reproducible gracias al código público en NJU-PCALab/LUVE y al paper ICML 2026.
- Contenido para pantallas de gran formato y señalización digital: la salida 4K de 2176x3840 puede reescalarse o recortarse para cartelería digital y escaparates sin pérdida evidente de detalle en el refinado.
- Generación de loops y transiciones de escena para vídeo vertical: 49 fotogramas a 15 FPS cubren bucles cortos que pueden encadenarse en piezas más largas mediante edición posterior.
- Evaluación comparativa de cascadas latentes: los checkpoints permiten medir el coste de añadir VLU + HCR frente a generar directamente a alta resolución, con hiperparámetros fijos (50 pasos de baja resolución, 50 pasos HCR con 5 de prefijo omitido, CFG 5, semilla 0).
- Integración en pipelines de generación automática de vídeo bajo demanda: la CLI `luve-generate` y la carga desde directorios locales (`--model`, `--wan-model-dir`, `--gpu`) permiten automatizar trabajos por lotes en servidores Linux con Python 3.10.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma numérica. El autor indica que la memoria GPU necesaria depende de la resolución, el número de fotogramas y la implementación de atención.
- GPU recomendadas: no se especifican modelos concretos; el runtime requiere una GPU CUDA compatible con BF16 sobre Linux con Python 3.10.
- Posibilidad de ejecución en GPU de consumo: no disponible. El repositorio pesa 6.5 GB e incluye los checkpoints de 2K y 4K; además, hay que descargar aparte los componentes de Wan2.1-T2V-1.3B (incluido el codificador T5 umt5-xxl en BF16), lo que incrementa el requisito de memoria.
- Opciones de despliegue: runtime propio LUVE inference 0.3.0 con la CLI `luve-generate`. No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Los costes de pasos son 50 pasos para la generación de baja resolución y 50 pasos para el scheduler HCR (con 5 pasos de prefijo omitidos) en cada resolución.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion de salida | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LUVE 2K/4K | No disponible en total; base Wan2.1-T2V-1.3B de 1.3B | 1472x2560 (2K) y 2176x3840 (4K), 49 fotogramas, 15 FPS | No disponible | CC-BY-4.0 | Hugging Face (zhihefang/LUVE) y GitHub NJU-PCALab/LUVE |
| Wan-AI/Wan2.1-T2V-1.3B | 1.3B | No disponible en la informacion proporcionada | No disponible | No disponible | Hugging Face (Wan-AI/Wan2.1-T2V-1.3B) |
| Otros modelos texto-a-video de alta resolucion | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es con el modelo base Wan2.1-T2V-1.3B, del que LUVE hereda el generador de baja resolución y los componentes de codificación de texto y VAE. No hay datos en la información disponible para comparar rendimiento numérico con otras alternativas.

## Limitaciones y advertencias

- Dependencia externa obligatoria: los componentes de Wan2.1-T2V-1.3B (generador de baja resolución, T5 umt5-xxl, tokenizador y VAE) no están incluidos y la generación no los descarga automáticamente; es necesario obtenerlos aparte.
- Riesgo de alucinación y artefactos visuales: como todo modelo de difusión de vídeo, puede generar contenido inconsistente con el prompt o artefactos temporales; no se publican métricas de fidelidad en la información disponible.
- Resolución y duración acotadas: las salidas documentadas son de 49 fotogramas a 15 FPS (aproximadamente 3,3 segundos) y solo en los perfiles 2K y 4K incluidos; no se mencionan otras duraciones.
- Idiomas: no se especifican idiomas soportados para el texto de entrada; el condicionamiento depende del T5 del modelo base.
- Sesgos: no se documentan análisis de sesgo ni evaluación de seguridad del contenido generado.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo base Wan2.1-T2V-1.3B tiene su propia licencia, no detallada en la información disponible, que debe revisarse antes de distribuir derivados.
- Requisitos de entorno estrictos: Linux, Python 3.10 y GPU CUDA con BF16; la VRAM necesaria no está cuantificada y crece con resolución, número de fotogramas y elección de la implementación de atención.
- Detalle de enrutado sensible: la selección de experto (atención de baja frecuencia frente a FFN de alta frecuencia) depende del timestep original en escala de 1000 pasos (`t >= 875` frente a `t < 875`) y se ejecuta antes de la conversión a BF16, por lo que modificar el scheduler o cambiar a BF16 prematuramente puede alterar el comportamiento.
- Runtime en versión temprana: los checkpoints están ligados a LUVE inference 0.3.0; no se garantiza compatibilidad con otras versiones u otros motores de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhihefang/LUVE
- Paper (arXiv 2602.11564): https://arxiv.org/abs/2602.11564
- Código e instrucciones de instalación: https://github.com/NJU-PCALab/LUVE
- Modelo base Wan2.1-T2V-1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
