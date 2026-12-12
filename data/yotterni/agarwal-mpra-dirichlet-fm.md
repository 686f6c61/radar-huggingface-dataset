# yotterni/agarwal-mpra-dirichlet-fm

## Resumen

`agarwal-mpra-dirichlet-fm` es un generador de secuencias de ADN entrenado mediante flow matching en la variedad de Dirichlet, publicado por el usuario yotterni en Hugging Face. No es un modelo de lenguaje: se trata de un checkpoint de investigación biológica orientado al diseño controlable de ácidos nucleicos, concretamente a la generación de novo y al inpainting de secuencias reguladoras evaluadas con ensayos MPRA (Massively Parallel Reporter Assay) del benchmark conjunto de Agarwal.

El modelo forma parte del trabajo *Controllable nucleic acid sequence design via inpainting and activity profile conditioning* y se apoya en el framework propietario GenerativeLegNet del proyecto `synbioml/dna-inpaint`. El checkpoint publicado corresponde al paso 47.500 de entrenamiento y contiene únicamente los pesos del generador (156 tensores FP32, 40.242.294 parámetros), sin estado del optimizador ni datos de entrenamiento.

Su relevancia es acotada pero específica: ofrece pesos verificados byte a byte frente al checkpoint original, con una auditoría explícita del orden biológico de los canales de célula (HepG2, WTC11, K562), un detalle crítico porque la implementación original usaba nombres legacy que no coinciden con la identidad biológica real. No incluye código de inferencia ni adaptador para Transformers, por lo que su uso requiere el framework original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GenerativeLegNet con generador de flow matching en variedad de Dirichlet (no es un transformer de lenguaje) |
| Parámetros totales | 40.242.294 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en FP32) |
| Idiomas soportados | no aplica (modelo de secuencias de ADN) |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP32, 156 tensores) |

## Arquitectura y entrenamiento

El modelo implementa un generador de flow matching sobre la variedad de Dirichlet, una formulación adecuada para datos composicionales como las secuencias de nucleótidos, donde cada posición se representa como una distribución de probabilidad sobre {A, C, G, T}. El backbone es GenerativeLegNet, un framework propio del proyecto `synbioml/dna-inpaint`, no un transformer estándar. El checkpoint contiene 156 tensores FP32 que incluyen buffers persistentes del state dict, lo que sugiere normalización y estadísticas almacenadas junto a los pesos.

El entrenamiento se realizó sobre el benchmark conjunto de Agarwal, con etiquetas de célula correspondientes a HepG2, WTC11 y K562. Un aspecto técnico destacable es la discrepancia entre el orden interno de canales del checkpoint (HepG2, K562, WTC11 según las claves legacy) y el orden biológico real (HepG2, WTC11, K562), documentada y resuelta mediante un mapeo en `config.json` que debe aplicarse una sola vez en la frontera del modelo. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO, que en cualquier caso no aplican a este dominio.

## Capacidades

- Generación de novo de secuencias de ADN reguladoras con perfiles de actividad condicionados.
- Inpainting de secuencias: completar regiones enmascaradas preservando el contexto biológico.
- Condicionamiento por perfil de actividad MPRA, es decir, generar secuencias que se aproximen a un perfil de expresión objetivo.
- Modelado multi-célula con tres líneas (HepG2, WTC11, K562) mediante canales etiquetados.
- Generación composicional mediante flow matching en la variedad de Dirichlet, que garantiza salidas válidas sobre el símplex de nucleótidos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de propósito general.

## Casos de uso

- Diseño de promotores y enhancers sintéticos: el modelo genera secuencias candidatas condicionadas a un perfil de actividad objetivo, lo que permite explorar el espacio regulador antes de validación experimental.
- Inpainting de bibliotecas MPRA: dado un esqueleto de secuencia con regiones variables enmascaradas, el modelo rellena las posiciones manteniendo coherencia con el contexto y la línea celular seleccionada.
- Priorización de variantes reguladoras: se pueden generar secuencias alternativas en posiciones de interés y comparar sus perfiles predichos para priorizar experimentos.
- Aumento de datos para modelos reguladores: las secuencias generadas pueden servir como conjunto sintético de entrenamiento o validación para clasificadores de actividad entrenados con datos MPRA reales.
- Estudio comparativo de especificidad celular: al condicionar por HepG2, WTC11 o K562, permite analizar qué motivos produce el modelo para cada contexto celular.
- Reproducción de experimentos del paper: el checkpoint verificado byte a byte facilita replicar las evaluaciones de generación de novo e inpainting descritas en el trabajo original.
- Investigación metodológica en flow matching composicional: sirve como referencia para estudiar la variedad de Dirichlet aplicada a datos biológicos discretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que el generador fue evaluado en generación de novo e inpainting dentro del benchmark de Agarwal, pero no incluye cifras concretas de métricas como correlación de actividad, distancia a la distribución natural o especificidad celular.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP32 ocupa aproximadamente 161 MB (40,2 M parámetros × 4 bytes), por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060, RTX 4090 o incluso CPU son viables dado el tamaño reducido.
- Cabe en GPU consumer: sí, sin restricciones prácticas.
- Opciones de despliegue: no hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje. La carga requiere `safetensors` y `PyTorch`, y la ejecución exige el framework GenerativeLegNet del proyecto original, cuyo código público en la revisión `9cc3c8f` tiene un layout de módulos distinto al de la implementación probada.
- Latencia y throughput: no disponibles. Al ser un modelo pequeño, se espera inferencia rápida en GPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de generación de secuencias de ADN mediante flow matching en la variedad de Dirichlet con pesos públicos y licencia definida.

## Limitaciones y advertencias

- El repositorio no incluye el código de inferencia ni un adaptador AutoModel de Transformers; sin el framework GenerativeLegNet no se puede ejecutar el modelo.
- El código público del proyecto en la revisión `9cc3c8f` tiene un layout de módulos diferente al de la implementación evaluada, lo que puede impedir la carga directa.
- El orden de canales del checkpoint no coincide con la identidad biológica: debe aplicarse el mapeo de `config.json` (índice 1 = WTC11, índice 2 = K562) una sola vez en la frontera del modelo; de lo contrario, las predicciones por célula serán incorrectas.
- La licencia no está especificada, lo que impide determinar si el uso comercial está permitido.
- El benchmark evalúa predicciones del modelo y no establece actividad experimental ni especificidad biológica real; las secuencias generadas requieren validación wet-lab.
- No se dispone de información sobre sesgos del dataset de entrenamiento, composición ni posibles artefactos en las secuencias generadas.
- El checkpoint corresponde al paso 47.500; no se documenta si es el mejor checkpoint o simplemente el último guardado.
- No hay garantías de mantenimiento, soporte ni actualizaciones del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yotterni/agarwal-mpra-dirichlet-fm
- Repositorio del proyecto: https://github.com/synbioml/dna-inpaint
- Paper de referencia (citado en la model card): *Controllable nucleic acid sequence design via inpainting and activity profile conditioning* (no se proporciona URL directa)
