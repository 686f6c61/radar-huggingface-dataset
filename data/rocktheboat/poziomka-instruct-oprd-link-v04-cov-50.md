# RockTheBoat/poziomka-instruct-OPRD-Link-v04-cov-50

## Resumen
Poziomka Instruct OPRD-Link v0.4 cov step 50 es un checkpoint experimental de ajuste fino publicado por RockTheBoat sobre el modelo base `cpral/poziomka_instruct_eksperyment_bieg15_5214`. Utiliza una arquitectura `bailing_moe` (mezcla de expertos) con aproximadamente 4.120 millones de parametros totales en pesos, orientada al idioma polaco (`pl`) y especializada en instrucciones conversacionales.

El modelo se entrena mediante una tecnica de destilacion de conocimiento en linea denominada OPRD-Link, que combina respuestas on-policy con conversaciones supervisadas de replay para estabilizar el ajuste. La innovacion principal radica en el uso de proyecciones condicionales de White sobre matrices de covarianza normalizadas por traza, junto con objetivos de norma de gradiente por bloque repartidos al 50% entre geometria y replay supervisado.

Es relevante dentro del ecosistema de experimentacion en destilacion on-policy y ajuste fino de MoE pequenos en idiomas de menor representacion como el polaco. Se trata de un checkpoint intermedio (paso 50 del Run15) sin datos publicados de benchmarks, licencia declarada ni pipeline de inferencia definida, por lo que debe considerarse material de investigacion y no un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_moe (mezcla de expertos, custom_code) |
| Parametros totales | 4.119.797.632 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (pl) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La arquitectura es `bailing_moe`, un transformer de mezcla de expertos con codigo personalizado (`custom_code`) que requiere `trust_remote_code` para su carga. El checkpoint parte del modelo base `cpral/poziomka_instruct_eksperyment_bieg15_5214` y aplica 50 pasos de actualizacion OPRD-Link. Cada paso combina 64 respuestas on-policy con 8 conversaciones supervisadas de replay. El objetivo geometrico emplea proyecciones condicionales de White que igualan matrices de covarianza normalizadas por traza, y la norma de gradiente por bloque se reparte al 50% entre geometria y replay supervisado.

Durante el entrenamiento los routers permanecieron congelados y PowerOPD se desactivo. La tasa de aprendizaje pico fue de 5e-6. El autor advierte que las tres evaluaciones Łodyga promediaron 2,17 en global (2,28 en el primer turno y 2,05 en el segundo), frente a 2,25 del Run15, y que esta comparacion no permite aislar la contribucion de la geometria respecto al replay supervisado.

## Capacidades
- Generacion de texto instructivo en polaco.
- Conversacion multiturno supervisada y respuestas on-policy.
- Destilacion de conocimiento mediante la metodologia OPRD-Link.
- Operacion como MoE con routers congelados (sin re-enrutamiento adaptativo durante el ajuste).
- Capacidad de codigo, razonamiento avanzado, matematicas, vision, tool calling o modo pensamiento: no disponible en la informacion proporcionada.

## Casos de uso
- Investigacion sobre destilacion on-policy: sirve como referencia reproducible para evaluar la estabilidad de objetivos geometricos tipo proyecciones de White en MoE pequenos.
- Ajuste fino experimental en polaco: util como punto de partida para experimentos de instruccion en un idioma con poca cobertura de modelos open source.
- Estudio comparativo de ablaciones: permite comparar el efecto del reparto 50/50 entre geometria y replay frente al Run15 completo.
- Prototipado de asistentes conversacionales en polaco: se puede emplear en demos controladas que requieran respuestas instructivas en dicho idioma, siempre que se valide la calidad manualmente.
- Marco de replicacion: el codigo de entrenamiento en `github.com/adamo1139/OPRD-Link` permite reproducir la receta y adaptarla a otros modelos base.
- Analisis de comportamiento de MoE congelados: adecuado para estudiar como evolucionan las representaciones sin tocar los routers durante el ajuste.

## Benchmarks y rendimiento
Unica evaluacion publicada: tres pruebas Łodyga promediaron 2,17 en global, con 2,28 en el primer turno y 2,05 en el segundo. El Run15 completo obtuvo 2,25 global. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: con 4.120 millones de parametros totales en MoE, la inferencia en BF16 requiere en torno a 8-9 GB solo para pesos, mas overhead de activaciones; no disponible un valor oficial.
- Cuantizacion: no se documentan formatos GGUF, AWQ ni GPTQ para este checkpoint.
- GPU consumidoras: un modelo de ~4B en BF16 puede caber ajustado en GPU de 12-16 GB (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090); en FP32 o con contexto largo puede requerir 24 GB o mas.
- GPU de centro de datos: A100, H100 u L40S para inferencia con margen y despliegues concurrentes.
- Opciones de despliegue: al usar `custom_code` con `bailing_moe`, vLLM, TGI o llama.cpp requieren soporte especifico de esa arquitectura; no disponible confirmacion de compatibilidad en la informacion aportada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. No se han identificado en la informacion proporcionada modelos comparables por tamano, arquitectura o especializacion en polaco.

## Limitaciones y advertencias
- Es un checkpoint intermedio (step 50 del Run15) y su evaluacion global es inferior a la del Run15 completo (2,17 frente a 2,25).
- La comparativa publicada no aisla la contribucion de la geometria respecto al replay supervisado.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- El modelo requiere `custom_code` y `trust_remote_code`, con el riesgo de seguridad que ello implica; el autor recomienda revisar el codigo incluido antes de habilitarlo.
- Soporte unicamente en polaco; no hay evidencia de capacidades multilingues.
- Sin pipeline de inferencia definida ni datos de contexto, cuantizacion o benchmarks estandar.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible.
- Uso recomendado: investigacion y experimentacion, no produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/poziomka-instruct-OPRD-Link-v04-cov-50
- Modelo base: https://huggingface.co/cpral/poziomka_instruct_eksperyment_bieg15_5214
- Codigo de entrenamiento: https://github.com/adamo1139/OPRD-Link
