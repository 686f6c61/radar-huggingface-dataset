# PeytonT/omni-gemma-foreground

## Resumen

Omni Gemma · foreground es un manifiesto de investigación publicado en Hugging Face por el usuario PeytonT. No se trata de un modelo de lenguaje completo, sino de un complemento (attachment) del ecosistema Omni Gemma que gestiona la extracción de primer plano (foreground matting) a resolución completa. El propio autor indica explícitamente que el manifiesto no contiene ningún tensor de pesos de Gemma: la inferencia real la realiza un modelo ONNX externo, RMBG-2.0 de BRIA, que debe suministrarse por separado.

El propósito del componente es producir una máscara alfa suave (soft matte) del objeto saliente de una imagen, sin seleccionar una instancia concreta por nombre. El autor reporta que, sobre 27 imágenes públicas de alpha matting, la salida suave redujo el error medio en píxeles de transición de 0,182 (umbral duro) a 0,106, es decir, una mejora aproximada del 42 % en esa métrica concreta.

La relevancia es limitada y de nicho: es una pieza de investigación, sin descargas ni interacciones en el momento de la consulta, pensada para integrarse en el runtime Omni Gemma mediante un gestor de adjuntos. No es un modelo autónomo ni una alternativa a un LLM, y el autor no reclama paridad ni superioridad frente al modelo upstream. Se desconoce la licencia y los idiomas, y no hay pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Manifiesto de componente sobre backend ONNX externo (BRIA RMBG-2.0); no contiene pesos Gemma |
| Parametros totales | no disponible (el manifiesto no incluye tensores de pesos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Manifiesto; backend en ONNX suministrado aparte |

## Arquitectura y entrenamiento

El artefacto no es una red neuronal entrenada por el autor, sino un manifiesto que describe y orquesta un adjunto del runtime Omni Gemma. La capacidad de matting la aporta el modelo RMBG-2.0 de BRIA en formato ONNX, que el usuario debe proporcionar por separado; el manifiesto solo registra las identidades de los checkpoints implicados. Por tanto, no hay información sobre arquitectura interna, número de tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO en la información disponible.

La innovación descrita es de tipo post-procesado: en lugar de aplicar un umbral duro sobre la máscara, se genera una salida alfa suave que reduce el error en los píxeles de transición del contorno. El autor cuantifica esta mejora en 27 imágenes públicas de alpha matting, pasando de un error medio de 0,182 a 0,106. No se detalla la metodología de medición ni el desglose por imagen.

## Capacidades

- Extracción de primer plano saliente (salient foreground) a resolución completa.
- Generación de máscara alfa suave, con menor error en píxeles de transición que un umbral duro.
- Integración con el runtime Omni Gemma mediante adjuntos: `python omni_hub.py attach foreground --root model`.
- Desactivación del componente sin alterar otros adjuntos ni el checkpoint de Gemma: `python omni_hub.py detach foreground --root model`.
- Registro de identidades de checkpoints para trazabilidad del backend RMBG-2.0.
- No selecciona una instancia concreta por nombre; solo separa el objeto saliente del fondo.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling ni capacidades multilingües propias.

## Casos de uso

- Segmentación de producto en catálogos de e-commerce: el componente genera una máscara alfa suave del producto para componerlo sobre fondos neutros, aprovechando la reducción de error en bordes (de 0,182 a 0,106) que mejora la calidad del recorte en pelo, tejidos y contornos difusos.
- Preprocesado para pipelines de edición fotográfica: se integra como etapa de matting previa a la composición, de modo que el equipo de retoque recibe una máscara de transición suave en lugar de un recorte binario con halos.
- Generación de assets para vídeo o streaming: al operar sobre imágenes a resolución completa, sirve para producir máscaras de primer plano reutilizables en composición de capas en postproducción.
- Investigación en alpha matting: el manifiesto permite reproducir la comparación entre umbral duro y salida suave sobre el conjunto de 27 imágenes públicas citado por el autor, como línea base para experimentos propios.
- Integración en el runtime Omni Gemma: equipos que ya usan ese runtime pueden añadir la capacidad de matting como adjunto sin tocar el checkpoint de Gemma, manteniendo el resto del stack intacto.
- Prototipado de separación fondo/primer plano en herramientas internas: al depender de un backend ONNX estándar (RMBG-2.0), se puede desplegar en entornos con soporte ONNX sin necesidad de GPUs de gran tamaño, aunque el rendimiento concreto no está documentado.

## Benchmarks y rendimiento

| Metrica | Umbral duro | Salida suave (este componente) |
|---|---|---|
| Error medio en píxeles de transición (27 imágenes públicas de alpha matting) | 0,182 | 0,106 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, y el autor declara explícitamente que esta vista previa de investigación no reclama paridad ni superioridad frente al modelo upstream.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del backend ONNX RMBG-2.0 que suministre el usuario, no del manifiesto.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; al ser un modelo de segmentación de imagen en ONNX, es plausible que quepa en GPUs de consumo, pero no hay datos que lo confirmen.
- Opciones de despliegue: runtime Omni Gemma mediante `omni_hub.py` con el adjunto `foreground`; backend ONNX externo (RMBG-2.0 de BRIA). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este componente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omni Gemma · foreground (PeytonT) | Manifiesto de matting sobre RMBG-2.0 ONNX | no disponible | no aplica | no disponible | Hugging Face, 0 descargas |
| BRIA RMBG-2.0 | Modelo de segmentación de primer plano | no disponible | no aplica | no disponible | Requerido aparte por el usuario |
| Omni Gemma (runtime base, PeytonT) | Runtime y gestor de adjuntos | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas opciones en la información proporcionada; la única métrica publicada es la del error en píxeles de transición frente a un umbral duro, no frente a otros modelos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no hace código ni matemáticas; cualquier expectativa en ese sentido es errónea.
- No contiene pesos de Gemma ni del modelo de matting; sin el backend RMBG-2.0 ONNX suministrado por el usuario, el componente no funciona.
- No selecciona una instancia concreta por nombre: extrae el objeto saliente, lo que falla en escenas con varios objetos relevantes.
- Licencia no disponible: no se puede confirmar el uso comercial ni las obligaciones de atribución, lo que bloquea su adopción en producción sin aclaración previa.
- Idiomas no aplicables, pero la ausencia de metadatos impide conocer restricciones regionales o de uso.
- El autor declara que es una vista previa de investigación sin reclamación de paridad o superioridad frente al modelo upstream; no debe tratarse como sustituto validado de RMBG-2.0.
- La métrica de error (0,182 frente a 0,106) se basa en 27 imágenes públicas; el tamaño reducido de la muestra limita la generalización a otros dominios.
- Riesgo de alucinación no aplicable en el sentido de los LLM, pero sí de errores de segmentación en bordes complejos (pelo, transparencias, movimiento).
- Sin descargas ni interacciones registradas: no hay evidencia de comunidad, mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PeytonT/omni-gemma-foreground
- Runtime y gestor de adjuntos Omni Gemma: https://huggingface.co/PeytonT/omni-gemma
- Requisitos y ejemplos del runtime: https://huggingface.co/PeytonT/omni-gemma/blob/main/README.md
