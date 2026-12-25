# OSMIA1/OPO-IA-Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

OPO-IA-Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantización GGUF de tipo "dynamic" (UD, Unsloth Dynamic) de un modelo Qwen4 de 35.000 millones de parámetros totales con 3.000 millones activos (A3B), es decir, una arquitectura de mezcla de expertos (MoE). Lo publica el usuario OSMIA1 en Hugging Face como re-subida de SC117/Qwen4-35B-A3B-abliterated-UD-GGUF, que a su vez deriva del cuantizado oficial de Unsloth (unsloth/Qwen4-35B-A3B-GGUF).

La variante "abliterated" implica que las direcciones de rechazo del modelo han sido suprimidas mediante abliteración, de modo que el modelo responde sin las negativas típicas de los modelos alineados. Se distribuye en formato GGUF para su uso con llama.cpp y derivados, e incluye el pipeline image-text-to-text declarado por el autor, aunque la model card disponible no detalla el componente de visión.

Su relevancia actual radica en combinar tres factores poco habituales: un MoE de gran tamaño con solo 3.000 millones de parámetros activos (coste de inferencia bajo para su tamaño total), cuantizaciones dinámicas que reducen el peso en disco y el consumo de VRAM, y un ajuste "uncensored" orientado a red-teaming e investigación de seguridad. El repositorio ocupa 272,4 GB, lo que indica que incluye múltiples niveles de cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformer; nombre Qwen4-35B-A3B |
| Parámetros totales | 35.000 millones (según el identificador del modelo) |
| Parámetros activos | 3.000 millones (según el identificador del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF dinámico (UD, Unsloth Dynamic); el autor menciona "todos los niveles" en la portada, pero no se enumeran los niveles concretos |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Nota: el recuento de parámetros de la ficha de Hugging Face aparece marcado como no verificado por la propia plataforma; los valores de 35B y A3B provienen del identificador del repositorio y del modelo base.

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos: de los 35.000 millones de parámetros totales, solo unos 3.000 millones se activan por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. El repositorio base (unsloth/Qwen4-35B-A3B-GGUF) procede de Unsloth, y la cadena de derivación es: Qwen4-35B-A3B → cuantización GGUF de Unsloth → abliterated-UD-GGUF de SC117 → re-subida de OSMIA1.

La modificación "abliterated" se aplica probablemente mediante abliteración de direcciones de rechazo, técnica que sustrae del espacio de activaciones la dirección asociada a la negativa a responder. La model card menciona además LoRA y "tensor-transplant", lo que sugiere que la adaptación se realizó con LoRA y transplante de tensores, aunque no se detallan los pasos. No hay información disponible sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto en inglés y chino, con etiquetas think para modos de razonamiento (según las etiquetas "reasoning" y "long-context" del repositorio).
- Razonamiento de varios pasos y cadena de pensamiento, habilitado por las etiquetas de "reasoning" y "long-context".
- Capacidad image-text-to-text declarada en el pipeline, aunque no se documenta el componente visual.
- Comportamiento "uncensored" orientado a red-teaming: el modelo no aplica las negativas habituales de los modelos alineados.
- Soporte de contexto largo: la etiqueta "long-context" está presente, pero no se especifica la ventana máxima.
- Uso con llama.cpp y servidores compatibles (Ollama, vLLM, TGI con backend GGUF si aplica).
- No se documentan tool calling ni function calling.

## Casos de uso

- Red-teaming y auditoría de seguridad: el modelo responde sin las negativas de alineamiento, lo que permite a investigadores de seguridad explorar respuestas en escenarios adversarios y evaluar la robustez de sistemas defensivos.
- Evaluación de sesgos y riesgos en modelos "sin censura": útil para estudiar qué comportamientos emergen al eliminar direcciones de rechazo y cómo mitigarlos en despliegues reales.
- Investigación en cuantización dinámica: el formato UD y los múltiples niveles permiten comparar la degradación de calidad entre cuantizaciones en un MoE grande con solo 3.000 millones de parámetros activos.
- Despliegue en hardware tipo consumer con llama.cpp: al activar solo 3.000 millones de parámetros por token, el coste de inferencia por token es bajo y puede servir para prototipos locales de generación de texto en inglés y chino.
- Generación de texto multilingüe inglés-chino: casos de traducción, resumen o reescritura en esos dos idiomas, con la advertencia de la ausencia de soporte documentado para castellano.
- Benchmark interno de modelos abliterated: comparar este modelo con otras variantes "uncensored" mediante prompts de referencia para decidir qué versión desplegar en entornos controlados.
- Análisis de imagen y texto a modo experimental: el pipeline image-text-to-text está declarado, aunque la documentación no detalla el soporte de visión; se usaría solo si se confirma en los archivos del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El autor no publica la lista de niveles de cuantización ni sus tamaños; el repositorio completo ocupa 272,4 GB, por lo que el nivel concreto elegido determina la VRAM necesaria.
- GPU recomendadas: no disponible. Con 3.000 millones de parámetros activos por token, el modelo MoE tiene un coste por token comparable al de un modelo denso de ~3B, pero los 35.000 millones totales deben residir en memoria (RAM o VRAM) para evitar swaps.
- GPU consumer: no disponible confirmado; depende del nivel de cuantización elegido y de si se recurre a offload a RAM del sistema.
- Opciones de despliegue: llama.cpp y servidores compatibles (Ollama, y vLLM/TGI si aceptan backups GGUF con el backend correspondiente).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OPO-IA-Qwen4-35B-A3B-abliterated-UD-GGUF | 35B/A3B (MoE) | no disponible | Apache 2.0 | GGUF en HF (4.135 descargas) | Variante abliterated y cuantizada |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B/A3B (MoE) | no disponible | Apache 2.0 | GGUF en HF | Origen de la re-subida |
| unsloth/Qwen4-35B-A3B-GGUF | 35B/A3B (MoE) | no disponible | Apache 2.0 | GGUF en HF | Base cuantizada sin abliterar |

No se dispone de datos de rendimiento para ninguno de los tres modelos en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo abliterado: al eliminar las direcciones de rechazo, el modelo puede generar contenido dañino, sesgado o inapropiado; no debe usarse en producción de cara al público sin filtros externos.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; el comportamiento sin alineamiento agrava el riesgo de afirmaciones inventadas en contextos sensibles.
- Idiomas: solo inglés y chino; no hay soporte documentado de castellano.
- Contexto: la ventana máxima no está disponible, así que no se puede planificar en producción sin verificarla.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad legal de las salidas del modelo recae en el desplegador.
- Recuento de parámetros no verificado por la plataforma; los valores de 35B/A3B provienen del identificador y del modelo base.
- Pipeline image-text-to-text declarado pero sin documentación del componente de visión; no asumir capacidades multimodales sin verificar los archivos del repositorio.
- Repositorio de 272,4 GB: la descarga puede ser lenta y el almacenamiento requerido es alto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OSMIA1/OPO-IA-Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo origen (SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base cuantizado (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Discord del autor: https://discord.gg/hKrYsatX9X
