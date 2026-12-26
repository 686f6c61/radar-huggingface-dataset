# yousa0624/qingka-food-qwen35-2b-lora-gguf

## Resumen

QingKa-Food-Text-LoRA es un adaptador LoRA en formato GGUF (F16) para llama.cpp, publicado por el usuario yousa0624, que especializa al modelo base Qwen3.5-2B en el registro y análisis de alimentos de la cocina china con orientación nutricional saludable ("qingka", esto es, comida ligera o baja en calorías). No es un modelo independiente: son 33,7 MB de pesos de adaptador que se superponen sobre el GGUF del modelo base de 2.000 millones de parámetros para la app QingKa.

El adaptador proviene de un PEFT LoRA (r=16, alpha=16) entrenado únicamente sobre las capas de lenguaje del modelo base, congelando la torre visual, por lo que es una variante de texto puro sin capacidades de reconocimiento de imágenes. Su interés radica en que demuestra un patrón de despliegue muy habitual en aplicaciones móviles: un cerebro de 2B cuantizado a Q4_K_XL que consume poca memoria y recibe capacidades de dominio mediante adaptadores LoRA intercambiables (texto frente a visión), todo bajo licencia Apache-2.0.

La ficha se basa exclusivamente en la model card publicada; no hay resultados de benchmark, datos de entrenamiento ni métricas de calidad disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA GGUF sobre transformer híbrido Qwen3.5 (capas GatedDeltaNet/SSM y capas de atención completa); el adaptador solo modifica las capas de lenguaje |
| Parametros totales | No disponible (adaptador de 33.664.640 B, 372 tensores: 186 módulos con lora_a/lora_b); el modelo base Qwen3.5-2B tiene 2.000 millones de parámetros aproximadamente |
| Parametros activos | No aplica (el adaptador no es MoE; el modelo base no se describe como MoE en la información disponible) |
| Longitud de contexto | No especificada en la model card; el ejemplo de uso emplea `-c 4096` con el modelo base |
| Tipos de cuantizacion | El adaptador se distribuye únicamente en F16; el modelo base corresponde a `Qwen3.5-2B-UD-Q4_K_XL.gguf` (UD-Q4_K_XL) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 (heredada del modelo base Qwen3.5; los datos de entrenamiento y las "etiquetas de plata" o silver labels quedan sujetos a las condiciones de sus respectivas fuentes) |
| Formato de pesos | GGUF (LoRA en GGUF para llama.cpp: `general.type=adapter`, `adapter.type=lora`, `adapter.lora.alpha=16`); origen PEFT en safetensors (`adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El modelo base `unsloth/Qwen3.5-2B` (revisión fija `fffbc0d8711cf87df6d1f97938c5e50ef94aadc7`) es un transformer híbrido en el que la mayor parte de las 24 capas (`blk.0..23`) emplean proyecciones lineales recurrentes GatedDeltaNet —tensores `ssm_alpha`, `ssm_beta`, `ssm_out` junto con `attn_qkv` y `attn_gate`— y solo hay 6 capas de atención completa estándar con tensores `attn_q`, `attn_k`, `attn_v` y `attn_output`. Las dimensiones son coherentes con un modelo 2B (`blk.0.attn_qkv.weight` es `[2048, 6144]`).

Sobre esa arquitectura, el adaptador LoRA se aplica a las proyecciones de atención, MLP (`ffn_gate`, `ffn_up`, `ffn_down`) y GatedDeltaNet del bloque de lenguaje, con rango r=16 y alpha=16. La conversión de PEFT a GGUF se realizó con `convert_lora_to_gguf.py` de llama.cpp (commit `0376b39f91ade6d482b3a863771cb18114c6fa9e`) con `--outtype f16`. La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o destilación; tampoco documenta la metodología de anotación de las etiquetas de referencia ("silver labels") citadas en la licencia.

## Capacidades

- Generación de texto en chino especializada en descripción, descomposición y registro dietético de platos de la cocina china.
- Estimación de información nutricional en el marco de la filosofía "qingka" (comida ligera, control calórico).
- Salida orientada a un contrato JSON propio de la app QingKa (la model card indica que debe verificarse en el primer arranque).
- Operación como adaptador intercambiable sobre el modelo base: no altera las capacidades del modelo, solo las especializa.
- Solo texto: no incluye visión, audio ni ningún otro tipo de modalidad; la conversión de la torre visual no está incluida.
- soporte de tool calling / function calling: no documentado en la model card.
- modo de razonamiento o etiquetas think: no documentado en la model card.
- Soporte multilingüe: no; el idioma declarado es únicamente chino.
- Agentes y razonamiento multi-paso: no documentado para este adaptador (heredado, en su caso, del modelo base).

## Casos de uso

- Registro dietético en la app QingKa: el modelo recibe libremente una descripción de la comida y devuelve el plato estructurado y sus estimaciones de calorías/macronutrientes, que la app almacena como entrada del diario; su tamaño de 2B en cuantización UD-Q4_K_XL permite ejecutarlo en el propio móvil.
- Interpretación de descripciones ambiguas de comidas chinas: frases como "un cuenco de arroz con tres trozos de cerdo estofado" se traducen a ingredientes y raciones estimadas, manteniendo términos culinarios regionales que un modelo generalista de este tamaño suele confundir.
- Recomendaciones de sustitución: dada la entrada de un plato de alta densidad calórica, puede proponer alternativas más ligeras en la misma familia culinaria.
- Sumidero de recetas e ingredientes para planificación de menús: el usuario describe los ingredientes disponibles y obtiene platos con su desglose aproximado, útil para generación de recetas de bajo coste energético.
- Etiquetado automático de registros existentes: pipelines de migración de la app pueden alimentar listas de platos en lote y obtener versiones normalizadas y anotadas con datos nutricionales.
- Pruebas de contrato JSON en CI: el adaptador actúa como fixture que comprueba que la app rechaza o valida correctamente las respuestas del modelo fuera de esquema, aunque la model card advierte que aún no se ha hecho una prueba de arranque en llama.cpp.
- Servicio de texto ligero en backend: con llama.cpp y una CPU o GPU mínima se pueden atender peticiones de registro en texto para usuarios que no usan la cámara, sin desplegar el modelo completo de visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador requiere cargar el modelo base `Qwen3.5-2B-UD-Q4_K_XL.gguf` junto con el LoRA; el pico de memoria lo determina el base en Q4, no el adaptador (33,7 MB).
- VRAM estimada para el modelo base de 2.000 millones de parámetros en Q4_K_XL: aproximadamente 1,5–2,5 GB de pesos más la caché KV (esta última crece con la longitud de contexto; con `-c 4096`, unos cientos de MB adicionales en FP16).
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 y superiores. En GPUs de memoria muy ajustada (6 GB o menos) con 4k de contexto puede ser necesario reducir contexto o usar una cuantización menor.
- Entorno de ejecución previsto: llama.cpp (`llama-cli --lora ...`; para escalar la intensidad, `--lora-scaled <archivo> <0.1–1.5>`), con `--jinja` y `--temp 0.1 --seed 3407` en el ejemplo del autor.
- Ejecución en móvil: el adaptador está pensado para la build de la app QingKa (descarga desde hf-mirror.com con respaldo en huggingface.co y verificación SHA-256) sobre el nivel "2B principal".
- vLLM, Ollama o TGI: no documentados para este aplicativo; el formato GGUF de LoRA es específico de llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `yousa0624/qingka-food-qwen35-2b-lora-gguf` (este) | Adaptador sobre base de 2B aprox. | No disponible (ejemplo usa 4096) | GGUF LoRA (F16) | Apache-2.0 | Solo texto, solo chino, dominio culinario chino |
| `yousa0624/qingka-food-vision-2b-gguf` | Base 2B aprox. | No disponible | GGUF (modelo fusionado con LoRA de visión) | Apache-2.0 (según la model card del adaptador) | Incluye torre visual; recomendado para cámara |
| `yousa0624/qingka-food-qwen35-2b-lora` (PEFT) | Adaptador sobre base de 2B aprox. | No disponible | `adapter_model.safetensors` | Apache-2.0 | Mismo entrenamiento en formato PEFT, r=16, alpha=16 |
| `unsloth/Qwen3.5-2B` (modelo base) | Aprox. 2.000 millones | No disponible | safetensors / GGUF | Apache-2.0 | Capacidades generales en chino; sin especialización culinaria |

No hay modelos comparables de dominio alimentario de terceros incluidos en la información disponible; la comparativa se limita a las variantes del propio autor y al modelo base.

## Limitaciones y advertencias

- Ambición funcional acotada: solo texto; la torre visual no se modifica, por lo que la captura de fotos depende del paquete de visión y este adaptador no la mejora.
- Idioma único: declarado exclusivamente chino; no debe esperarse cobertura de castellano ni de otras lenguas.
- Riesgo de alucinación nutricional: las cifras calóricas y de macronutrientes dependen de etiquetas de referencia ("silver labels") de fuentes cuya calidad no documenta la model card; un modelo de 2B puede inventar raciones o ingredientes en platos regionales poco comunes.
- Sin validación de extremo a extremo: el autor indica explícitamente que no hizo una prueba local de inferencia en llama.cpp tras la conversión; solo comprobó nombres y formas de los tensores frente a la cabecera del GGUF base. La conformidad con el contrato JSON de QingKa debe verificarse antes de producción.
- Requisito de emparejamiento exacto con el base: el adaptador se generó contra la revisión `fffbc0d8711cf87df6d1f97938c5e50ef94aadc7` de `unsloth/Qwen3.5-2B` y el GGUF UD-Q4_K_XL de `unsloth/Qwen3.5-2B-GGUF`; emparejarlo con otras cuantizaciones o revisiones puede desalinear las proyecciones.
- Licencia: Apache-2.0 para los pesos, pero los datos de entrenamiento y las etiquetas de plata quedan sujetos a las condiciones de sus respectivas fuentes, lo que puede condicionar el uso comercial de los resultados derivados.
- Adopción mínima: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de evaluación por terceros.
- Ajuste del escalado: `--lora-scaled` debe mantenerse en el rango recomendado (0,1–1,5); valores mayores pueden degradar el formato de salida y la coherencia.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/yousa0624/qingka-food-qwen35-2b-lora-gguf
- Adaptador PEFT de origen (código): https://huggingface.co/yousa0624/qingka-food-qwen35-2b-lora
- Variante de visión para la cámara: https://huggingface.co/yousa0624/qingka-food-vision-2b-gguf
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- GGUF del modelo base: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- llama.cpp (script `convert_lora_to_gguf.py`, commit `0376b39f91ade6d482b3a863771cb18114c6fa9e`): https://github.com/ggerganov/llama.cpp
