# Xylolabs/omnivla-original-Tenstorrent-Tensix

## Resumen

OmniVLA original para Tenstorrent Tensix es un paquete de pesos de inferencia derivado de la política de navegación robótica NHirose/omnivla-original, preparado por Xylolabs para su despliegue en NPUs Tenstorrent Tensix (familias Wormhole y Blackhole). No se trata de un modelo de lenguaje generalista, sino de un componente de un sistema de visión-lenguaje-acción (VLA) orientado a navegación robótica: extrae características visuales con DINOv2 y SigLIP, proyecta entradas multimodales y de pose, y ejecuta 32 bloques bidireccionales de prefijo de lenguaje más una cabeza de regresión de acciones.

El paquete elimina cabezas de lenguaje y visión no utilizadas, bloques finales de visión no empleados, la cabeza de distancia y el adaptador LoRA separado, conservando únicamente los pesos necesarios para la política de navegación. El repositorio ocupa 15,0 GB en formatos BF16 y FP32, con pesos en safetensors y un cargador en Python que permite transmitir componentes individuales (por ejemplo, `llm_00`).

Su relevancia radica en que ofrece una ruta de despliegue de un modelo VLA de navegación sobre aceleradores Tenstorrent, un ecosistema alternativo a GPU, manteniendo la atención bidireccional del prefijo y el recorte de tokens de acción del modelo original. La licencia es compuesta (OmniVLA MIT, Llama 2 y Apache 2.0), lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion): extractores DINOv2 y SigLIP, proyeccion multimodal/pose, 32 bloques bidireccionales de prefijo de lenguaje y cabeza de regresion de acciones |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y FP32 (sin cuantizacion publicada en este paquete) |
| Idiomas soportados | ingles (en) |
| Licencia | omnivla-mit-llama2-apache2 (compuesta: OmniVLA MIT, Llama 2 y Apache 2.0) |
| Formato de pesos | safetensors (BF16/FP32), con cargador `load_components.py` |
| Tamano del repositorio | 15,0 GB |
| Modelo base | NHirose/omnivla-original |
| Pipeline | robotics (navegacion) |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |

## Arquitectura y entrenamiento

El paquete conserva la arquitectura del OmniVLA original: extraccion de caracteristicas penultimas con DINOv2 y SigLIP, entradas de parches, proyeccion multimodal y de pose, embedding, 32 bloques bidireccionales de prefijo de lenguaje, normalizacion final y cabeza de regresion de acciones. La atencion del prefijo es bidireccional, un detalle que el autor advierte que debe preservarse al integrar el modelo, junto con el recorte de tokens de accion original.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El modelo hereda componentes de Llama 2, DINOv2 y SigLIP, segun la seccion de citacion de la model card. El paquete es una preparacion para NPUs Tensix, no un reentrenamiento: se excluyen cabezas y bloques no usados y se conservan los pesos de inferencia de la politica de navegacion.

## Capacidades

- Navegacion robotica basada en vision y lenguaje: la politica produce acciones a partir de observaciones visuales y de pose.
- Extraccion de caracteristicas visuales con DINOv2 y SigLIP (caracteristicas penultimas y entradas de parche).
- Proyeccion multimodal y de pose para fusionar observaciones con instrucciones.
- Razonamiento de prefijo bidireccional mediante 32 bloques de lenguaje.
- Regresion de acciones como salida final de la politica.
- Soporte de carga por componentes individuales en safetensors para inspeccion y transmision selectiva.
- Capacidades de tool calling, agentes, thinking mode, vision generativa o audio: no disponibles en este paquete.
- Multilingue: solo ingles segun los metadatos.

## Casos de uso

- Navegacion autonoma en interiores: el modelo recibe observaciones visuales y de pose y genera acciones de movimiento; es adecuado porque conserva la cabeza de regresion de acciones y la atencion bidireccional del prefijo necesaria para la politica original.
- Robots de servicio con instrucciones en lenguaje natural: la proyeccion multimodal permite condicionar la trayectoria a comandos textuales en ingles, integrando vision y lenguaje en un unico pase.
- Despliegue en aceleradores Tenstorrent: el paquete esta preparado para NPUs Wormhole y Blackhole, lo que permite ejecutar la politica fuera de GPU en entornos con requisitos de eficiencia energetica o suministro.
- Investigacion en VLA: al conservar solo los componentes de inferencia de la politica, facilita el estudio de la atencion bidireccional del prefijo y del recorte de tokens de accion sin cargar cabezas no usadas.
- Integracion en pipelines de robotica con carga selectiva: el cargador `load_components.py` permite transmitir componentes como `llm_00` por separado, util para validar capas o depurar la integracion.
- Prototipado de politicas de navegacion en simulacion: los pesos en BF16/FP32 permiten evaluar la politica en entornos simulados antes de transferirla a hardware Tensix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 15,0 GB en BF16/FP32, por lo que la huella de memoria de inferencia sera del orden de esa cifra mas los buffers de activacion.
- GPU recomendadas: no disponibles; el objetivo declarado son NPUs Tenstorrent Tensix (Wormhole y Blackhole), no GPU.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada; el tamano de 15,0 GB sugiere que no cabe en GPU de consumo de 8-12 GB sin cuantizacion adicional, que no se ofrece en este paquete.
- Opciones de despliegue: carga con PyTorch y safetensors mediante `load_components.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/omnivla-original-Tenstorrent-Tensix | no disponible | no disponible | VLA de navegacion para Tensix | omnivla-mit-llama2-apache2 | Hugging Face (0 descargas) |
| NHirose/omnivla-original | no disponible | no disponible | VLA de navegacion original | OmniVLA MIT (con herencia Llama 2 y Apache 2.0) | Hugging Face |
| Modelos VLA generalistas (p. ej. familias basadas en Llama 2) | no disponible | no disponible | Vision-lenguaje-accion | variable | no disponible |

No se dispone de datos suficientes para una comparativa numerica con alternativas de la misma categoria; los parametros y el contexto de los modelos comparados no estan en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia compuesta: el archivo conserva los terminos MIT de OmniVLA, el acuerdo comunitario y la politica de uso aceptable de Llama 2, y los terminos Apache 2.0 del backbone. El uso comercial esta sujeto a esas condiciones y a la atribucion obligatoria de Llama 2 en `NOTICE`.
- Solo ingles: los metadatos declaran un unico idioma, por lo que las instrucciones en castellano no estan soportadas de forma declarada.
- Paquete parcial: se excluyen cabezas de lenguaje y vision no usadas, bloques finales de vision, la cabeza de distancia y el adaptador LoRA; no es un modelo autonomo y requiere la arquitectura original, el tokenizer, el procesador de imagenes y el mapeo de nombres de componentes.
- Dependencia de integracion: es obligatorio preservar la atencion bidireccional del prefijo y el recorte de tokens de accion original; alterarlos invalida la politica.
- Riesgo de alucinacion y sesgos: no se han publicado evaluaciones en la informacion disponible; al ser una politica de navegacion, los errores se manifiestan como acciones incorrectas, con riesgo fisico en robots reales.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en la informacion proporcionada.
- Proyecto comunitario: no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/omnivla-original-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/NHirose/omnivla-original
- Proyecto OmniVLA: https://github.com/NHirose/OmniVLA
- Repositorio de herramientas Tensix: https://github.com/XylolabsInc/tensix-bfp-gptq
- Llama 2: https://huggingface.co/meta-llama/Llama-2-7b-hf
- DINOv2: https://huggingface.co/facebook/dinov2-with-registers-large
- SigLIP: https://huggingface.co/timm/vit_so400m_patch14_siglip_224.webli
