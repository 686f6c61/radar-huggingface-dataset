# richardyoung/gemma-4-31B-it-SOM-heretic

## Resumen

Gemma 4 31B it SOM heretic es una variante "abliterated" (decensurada) del modelo multimodal Gemma 4 31B it de Google, publicada por el usuario richardyoung en Hugging Face. La intervencion principal consiste en la eliminacion de las direcciones de rechazo (refusal directions) del modelo base mediante tecnicas de abliteration y SOM (probablemente "steering on manifold" o similar), de modo que el modelo responde a peticiones que el original rechazaria por sus politicas de seguridad. El modelo conserva la arquitectura y capacidades del Gemma 4 31B it original.

Con 31.273.086.512 parametros totales (unos 31,3 mil millones) y un pipeline image-text-to-text, se trata de un modelo multimodal que acepta imagen y texto como entrada y genera texto. El repositorio ocupa 62,6 GB en formato safetensors y requiere transformers para su carga. Es una publicacion reciente (creada en noviembre de 2026) con muy poca traccion en la comunidad: 65 descargas y 0 likes en el momento de la consulta.

La relevancia de esta ficha radica en que documenta un caso de fine-tuning no oficial sobre un modelo de Google, con implicaciones importantes para produccion: la licencia declarada es apache-2.0 pero el acceso esta restringido (gated) y el modelo base es de Google, lo que introduce incertidumbres legales y de seguridad que conviene evaluar antes de cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Gemma 4 31B it |
| Parametros totales | 31.273.086.512 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo solo en safetensors; sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (declarada en el repo) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo de la familia Gemma 4 (transformer) con capacidades multimodales image-text-to-text, derivado por fine-tuning del checkpoint google/gemma-4-31B-it. No se especifican el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se emplearon tecnicas de RLHF o DPO en la variante heretic.

La innovacion tecnica declarada en las etiquetas es la combinacion de "heretic", "abliterated" y "SOM": tecnicas de modificacion de pesos orientadas a eliminar el comportamiento de rechazo del modelo base, presumiblemente mediante la identificacion y sustraccion de direcciones en el espacio de activaciones asociadas a respuestas de negativa. No se aportan detalles sobre el procedimiento exacto, el numero de capas intervenidas ni el impacto medido sobre las capacidades originales.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Gemma 4 31B it.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y razonamiento sobre contenido grafico.
- Respuesta a peticiones que el modelo base rechazaria, gracias a la eliminacion de las direcciones de rechazo (comportamiento "uncensored").
- Razonamiento y codigo: capacidades presumiblemente conservadas del Gemma 4 31B it, aunque no se documenta su degradacion tras la abliteration.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente para esta variante.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta relleno).
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio para analizar como la abliteration afecta al comportamiento de rechazo y que capacidades se degradan, comparando respuestas con el Gemma 4 31B it original en un entorno controlado.
- Red teaming y evaluacion de robustez: util para probar clasificadores de contenido y filtros de seguridad, ya que genera respuestas que los modelos alineados bloquean, permitiendo validar la eficacia de las defensas.
- Generacion de contenido creativo sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas sensibles, donde el modelo base aplicaria negativas; adecuado por su tamano de 31B para mantener coherencia en textos largos.
- Analisis de imagenes en flujos internos de investigacion: al ser image-text-to-text, puede describir y razonar sobre imagenes en entornos donde no se requiere el filtrado del modelo base, por ejemplo datasets de estudio.
- Prototipado de asistentes conversacionales especializados: su naturaleza conversacional y su tamano permiten construir demos de atencion al cliente o asistentes de dominio acotado, siempre que se acepten los riesgos de contenido no filtrado.
- Experimentacion academica con tecnicas de edicion de pesos: investigadores pueden usar el checkpoint para reproducir o comparar metodologias de abliteration y SOM frente a otras variantes heretic publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16): aproximadamente 62 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se necesitan 2 GPU de 80 GB o configuraciones equivalentes.
- Cuantizacion a 8 bits: en torno a 31-35 GB de VRAM, viable en una A100 40 GB o H100.
- Cuantizacion a 4 bits: en torno a 16-18 GB de VRAM, potencialmente ejecutable en una RTX 4090 (24 GB) o RTX 3090, aunque no se publican pesos GGUF en el repo y habria que generarlos.
- GPU recomendadas: A100 80 GB, H100 80 GB para precision completa; A100 40 GB o L40S para 8 bits; RTX 4090/3090 para 4 bits con margen ajustado.
- Opciones de despliegue: transformers (libreria declarada); vLLM, TGI, llama.cpp u Ollama no estan confirmados para esta variante, y la falta de pesos GGUF obliga a conversion previa para llama.cpp/Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Acceso | Notas |
|---|---|---|---|---|---|---|
| gemma-4-31B-it-SOM-heretic (este) | 31,3 B | no disponible | Si (image-text-to-text) | apache-2.0 declarada | Gated | Variante abliterated no oficial |
| google/gemma-4-31B-it | 31,3 B (presumible) | no disponible | Si | licencia Gemma de Google | Gated | Modelo base oficial, alineado |
| Otras variantes heretic/abliterated de la familia Gemma | variable | no disponible | variable | variable | variable | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina las negativas de seguridad: el modelo puede generar contenido danino, ilegal o sensible sin filtro, lo que lo hace inadecuado para aplicaciones de cara al publico sin capas de moderacion adicionales.
- Riesgo elevado de alucinacion y de degradacion de capacidades: la edicion de pesos puede afectar al razonamiento, al codigo y a la fidelidad factual respecto al Gemma 4 31B it original; no se documenta ninguna evaluacion al respecto.
- Licencia ambigua: el repo declara apache-2.0, pero el modelo base es de Google y su licencia original (Gemma) impone condiciones de uso; la redistribucion y el uso comercial de esta variante deben revisarse con cuidado.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion a la integracion en pipelines automatizados.
- Idiomas no declarados: no hay garantia documentada de soporte multilingue mas alla del comportamiento heredado del modelo base.
- Contexto no documentado: se desconoce la ventana de contexto efectiva de esta variante.
- Sin cuantizaciones publicadas: no hay GGUF ni AWQ/GPTQ en el repo, lo que complica el despliegue en hardware de consumo.
- Traccion minima: 65 descargas y 0 likes; no hay evidencia de comunidad, issues resueltos ni validacion independiente.
- Sin benchmarks: no se puede verificar que las capacidades del modelo base se conserven tras la intervencion.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/gemma-4-31B-it-SOM-heretic
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Paper referenciado (arxiv:2607.02770): https://arxiv.org/abs/2607.02770
- Paper referenciado (arxiv:2611.17846): https://arxiv.org/abs/2611.17846
