# voicort/sn92-generalist-r2-j

## Resumen

voicort/sn92-generalist-r2-j es un modelo alojado en Hugging Face por el usuario voicort, etiquetado como modelo de decisión (decision-model) dentro del ecosistema "reax" y con la arquitectura gemma4. El repositorio declara el pipeline text-classification, aunque sus tags incluyen image-text-to-text, lo que sugiere capacidad multimodal de entrada (imagen y texto) orientada a producir una clasificación o decisión. Cuenta con 31.273.088.876 parámetros en pesos safetensors y un tamaño de repositorio de 62,6 GB, lo que sitúa al modelo en la escala de los 31B.

El modelo es relevante por su combinación poco habitual: una base de la familia Gemma 4 con un propósito declarado de clasificación/decisión y un formato compatible con endpoints de inferencia. Sin embargo, la información pública es muy escasa: no hay model card descriptiva, no se declaran idiomas soportados, no hay benchmarks publicados y el acceso está restringido (gated), requiriendo aceptar condiciones en Hugging Face. Con solo 4 descargas y 0 likes en el momento de la consulta, se trata de un artefacto reciente y de baja difusión.

La licencia Apache 2.0 facilita el uso comercial, pero la ausencia de documentación técnica verificable obliga a tratar cualquier afirmación sobre entrenamiento, datos o rendimiento como no confirmada. Esta ficha refleja exclusivamente los metadatos disponibles y marca explícitamente como "no disponible" todo aquello que no puede verificarse.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | gemma4 (según tag del repositorio); detalles internos no disponibles |
| Parámetros totales | 31.273.088.876 |
| Parámetros activos | no disponible (no se declara configuración MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ/GPTQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio etiqueta el modelo como gemma4, lo que indica que se apoya en la familia Gemma de Google, aunque no se especifica la variante exacta ni si se trata de un ajuste fino, una destilación o un modelo entrenado desde cero sobre dicha arquitectura. Los tags incluyen image-text-to-text, lo que apunta a un codificador multimodal que acepta imágenes y texto como entrada, coherente con las capacidades multimodales de las generaciones recientes de Gemma. El pipeline declarado es text-classification, de modo que la salida esperada sería una etiqueta o decisión, no texto libre.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. Tampoco se documenta el proceso de alineación ni si el modelo incorpora un modo de razonamiento explícito. Cualquier afirmación sobre estos aspectos sería especulativa y no debe asumirse en producción.

## Capacidades

- Clasificación de texto: el pipeline declarado (text-classification) sugiere salida de etiquetas o decisiones sobre entradas textuales.
- Entrada multimodal imagen-texto: el tag image-text-to-text indica que el modelo puede recibir imágenes junto con texto, aunque no se detalla el formato exacto ni la resolución soportada.
- Modelo de decisión ("decision-model"): orientado a tareas de selección o clasificación dentro del ecosistema reax, sin documentación pública sobre el esquema de etiquetas.
- Compatibilidad con endpoints: el tag endpoints_compatible indica que puede desplegarse mediante la infraestructura de inferencia de Hugging Face.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Modo thinking, visión avanzada o audio: no disponible más allá del tag multimodal.

## Casos de uso

- Clasificación de contenido en pipelines de moderación: dado el pipeline text-classification, el modelo podría emplearse para etiquetar textos entrantes (spam, categorías temáticas, toxicidad) en un servicio de backend, siempre que se valide el esquema de salida con datos propios dada la falta de documentación.
- Enrutamiento de tickets de soporte: usar la salida de clasificación para asignar incidencias a colas o equipos concretos, aprovechando el formato compatible con endpoints para integrarlo tras una API.
- Análisis de documentos con imagen y texto: el tag image-text-to-text permitiría procesar capturas, formularios escaneados o figuras acompañadas de texto para emitir una decisión o categoría, útil en digitalización de expedientes.
- Filtrado previo en sistemas RAG: clasificar consultas o fragmentos recuperados antes de pasarlos a un modelo generador, reduciendo coste y latencia en la cadena.
- Etiquetado asistido en anotación de datasets: generar preetiquetas sobre corpus propios para acelerar el trabajo de anotadores humanos, con revisión posterior obligatoria por la ausencia de benchmarks.
- Evaluación comparativa interna: servir como baseline de clasificación multimodal en experimentos de I+D, dado su tamaño de 31B y su licencia permisiva, midiendo su comportamiento frente a alternativas documentadas.
- Prototipado de agentes de decisión: integrar el modelo como componente de selección de acción en un agente, con validación exhaustiva antes de cualquier despliegue real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (BF16/FP16): aproximadamente 62 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 80 GB por GPU.
- Cuantización a 8 bits: en torno a 31-35 GB de VRAM, viable en una A100 40 GB o H100 80 GB.
- Cuantización a 4 bits: aproximadamente 16-20 GB, posible en RTX 4090 (24 GB) con margen limitado y contexto corto.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para precisión completa; A100 40 GB o L40S para 8 bits; RTX 4090/5090 para 4 bits en prototipos.
- Cabe en GPU de consumo: sí, en 4 bits y con contexto reducido; no en precisión nativa.
- Opciones de despliegue: transformers (librería declarada), endpoints de Hugging Face (tag endpoints_compatible); vLLM, llama.cpp, Ollama o TGI no están confirmados para esta arquitectura concreta y requerirían validación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| voicort/sn92-generalist-r2-j | 31,3B | no disponible | Apache 2.0 | Gated | Sin benchmarks ni model card; pipeline text-classification |
| Gemma 2 27B (Google) | 27B | 8K | Gemma Terms | Abierto | Base documentada, benchmarks públicos, solo texto |
| Qwen2.5-VL 32B | 32B | 128K | Apache 2.0 | Abierto | Multimodal imagen-texto con benchmarks publicados |
| Llama 3.3 70B | 70B | 128K | Llama Community | Abierto | Mayor escala, solo texto, ampliamente evaluado |

La comparación es orientativa: al no disponerse de benchmarks ni de model card del modelo evaluado, no puede establecerse una superioridad o inferioridad cuantitativa frente a las alternativas. La principal ventaja del modelo es su licencia Apache 2.0 y su compatibilidad con endpoints; la principal desventaja es la opacidad total sobre entrenamiento y rendimiento.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan datos de entrenamiento, sesgos, idiomas ni esquema de etiquetas, lo que impide evaluar su idoneidad sin pruebas propias.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar pesos, lo que puede bloquear automatizaciones y pipelines de CI.
- Riesgo de alucinación y clasificaciones erróneas: sin benchmarks, no puede asumirse fiabilidad en dominios sensibles (salud, legal, finanzas).
- Idiomas no declarados: no hay garantía de comportamiento correcto en castellano ni en otros idiomas distintos del inglés.
- Contexto desconocido: no puede planificarse su uso en tareas de contexto largo sin medición previa.
- Sesgos potencialmente heredados de la base Gemma 4: no documentados en este repositorio.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar que los términos de la base Gemma subyacente no impongan restricciones adicionales.
- Baja tracción (4 descargas, 0 likes) y actualización reciente: no hay evidencia de mantenimiento ni de comunidad que reporte fallos.
- No confirmado el soporte en motores de inferencia populares (vLLM, llama.cpp): requiere validación técnica antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/voicort/sn92-generalist-r2-j
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
