# philipjohnbasile/Nonian-1.0-DFlash2-4bit

## Resumen

Nonian 1.0 DFlash2 4-bit es un modelo borrador (draft model) de 4 bits para decodificacion especulativa, desarrollado por Wisp Science Lab (publicado bajo el identificador philipjohnbasile) y derivado de incoai/Qwen4-35B-A3B-DFlash2. No es un modelo de texto autonomo: su funcion es proponer tokens candidatos que el modelo objetivo Nonian 1.0 Turbo (basado en Qwen4-35B-A3B) verifica, acelerando asi la generacion. Con 395.158.784 parametros (unos 416,8 MiB en pesos de 4 bits), esta pensado para ejecutarse en Apple Silicon mediante la libreria MLX.

El modelo parte de un fine-tune de RadixArk/Qwen4-35B-A3B-Dflash2 (Apache-2.0). Wisp Science Lab aplico 160 pasos de entrenamiento de adaptador sobre trazas del modelo (auto-destilacion), fusiono el adaptador y cuantizo 36 tensores a 4 bits con group_size=32, manteniendo 45 tensores en BF16. La similitud coseno en el espacio de pesos entre los tensores cuantizados y los BF16 fusionados es de 0,9968 en agregado (peor tensor 0,9960), una medida de fidelidad de cuantizacion, no de precision.

Su relevancia es practica: permite desplegar decodificacion especulativa en hardware de consumo Apple con un borrador pequeno y de alta fidelidad de cuantizacion, reduciendo la latencia de inferencia del modelo objetivo. El uso esta restringido a la build Fovea-EN (Turbo) del runtime de Nonian 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen4 (modelo borrador DFlash2 para decodificacion especulativa) |
| Parametros totales | 395.158.784 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (group_size=32) en 36 tensores; 45 tensores en BF16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un borrador DFlash2, es decir, un modelo auxiliar de menor tamano que propone secuencias de tokens candidatos para que el modelo objetivo las verifique en paralelo durante la decodificacion especulativa. Deriva de incoai/Qwen4-35B-A3B-DFlash2, a su vez fine-tune de RadixArk/Qwen4-35B-A3B-Dflash2, ambos Apache-2.0. El modelo objetivo final es Qwen/Qwen4-35B-A3B de Alibaba Cloud.

El proceso de adaptacion consistio en 160 pasos locales de entrenamiento de adaptador sobre trazas del modelo (auto-destilacion), seguido de la fusion del adaptador y la requantizacion a 4 bits de 36 tensores con group_size=32. Los 45 tensores restantes se conservan en BF16. La fidelidad de cuantizacion se documento con una similitud coseno en el espacio de pesos de 0,9968 agregada y 0,9960 en el peor tensor (auditoria en quant_audit.json). No se detalla la composicion del dataset de entrenamiento ni el numero de tokens utilizados.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa junto al modelo objetivo Nonian 1.0 Turbo.
- Aceleracion de inferencia mediante verificacion paralela de propuestas del borrador.
- Cuantizacion de 4 bits de alta fidelidad (coseno 0,9968) que reduce el uso de memoria frente al borrador en BF16.
- Ejecucion nativa en Apple Silicon a traves de MLX.
- Soporte de idioma ingles (unico idioma declarado).
- No es un modelo autonomo: no realiza generacion de texto, razonamiento, codigo ni tool calling por si mismo; esas capacidades residen en el modelo objetivo.

## Casos de uso

- Aceleracion de inferencia local en Mac: emparejar el borrador con Nonian 1.0 Turbo en el runtime de Nonian 1.0 para reducir la latencia de generacion en equipos Apple Silicon, aprovechando el bajo peso del borrador (416,8 MiB).
- Despliegue de decodificacion especulativa en hardware de consumo: al ocupar menos de 0,5 GB, el borrador deja espacio en memoria unificada para el modelo objetivo y el contexto.
- Servicio de chat de baja latencia en estaciones de trabajo Mac: usar el borrador para mejorar el tiempo hasta el primer token en aplicaciones interactivas.
- Experimentacion en investigacion sobre decodificacion especulativa: servir como componente reproducible para medir la tasa de aceptacion del borrador frente al modelo objetivo.
- Validacion de pipelines de cuantizacion: el repositorio incluye auditoria de fidelidad (quant_audit.json) util para estudiar el impacto de la cuantizacion de 4 bits en modelos borrador.
- Integracion en flujos de desarrollo con MLX: prototipar servidores de inferencia en macOS que requieran aceleracion sin GPU dedicada.
- Evaluacion comparativa de borradores: contrastar este borrador cuantizado con la version BF16 del mismo linaje para medir el coste de la cuantizacion en la tasa de aceptacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la similitud coseno en el espacio de pesos (0,9968 agregada, 0,9960 en el peor tensor), que mide fidelidad de cuantizacion y no precision ni velocidad de aceptacion.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 0,4 GB para los pesos del borrador (416,8 MiB), mas la memoria del modelo objetivo y el contexto.
- GPU recomendadas: Apple Silicon (requiere MLX); no se documenta soporte para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente para alojar tambien el modelo objetivo.
- Opciones de despliegue: runtime de philipjohnbasile/Nonian-1.0 con la build Fovea-EN (Turbo); carga mediante el parametro --dflash2-dir. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nonian-1.0-DFlash2-4bit | 395.158.784 | no disponible | 4 bits + BF16 | apache-2.0 | Hugging Face (MLX) |
| incoai/Qwen4-35B-A3B-DFlash2 | no disponible | no disponible | BF16 (presumible) | apache-2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como borrador junto al modelo objetivo Nonian 1.0 Turbo; no produce respuestas por si mismo.
- Compatibilidad restringida: actualmente solo carga con la build Fovea-EN (Turbo) del runtime de Nonian 1.0.
- Dependencia de plataforma: requiere MLX y Apple Silicon; no hay soporte documentado para otras plataformas.
- Idioma unico: solo se declara ingles, lo que limita su utilidad en otros idiomas.
- Riesgo de alucinacion: no aplica de forma directa al ser un borrador, pero una baja tasa de aceptacion degradaria la aceleracion; no se publican tasas de aceptacion.
- La metrica de similitud coseno no garantiza precision: mide fidelidad de pesos, no calidad de las propuestas.
- Licencia Apache-2.0 con avisos adicionales (LICENSE, LICENSE.IncoAI, NOTICE, THIRD_PARTY_NOTICES.md) que cubren la distribucion completa de Nonian 1.0; revisar antes de uso comercial.
- Sin descargas ni likes registrados en el momento de la consulta, lo que sugiere adopcion muy limitada y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/philipjohnbasile/Nonian-1.0-DFlash2-4bit
- Modelo base: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Ancestro del borrador: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo objetivo Nonian: https://huggingface.co/philipjohnbasile/Nonian-1.0-Turbo-MLX
- Runtime: https://huggingface.co/philipjohnbasile/Nonian-1.0
- Informe tecnico: https://wisp.science/research/wsl-tr-2026-01/
- Laboratorio: https://wisp.science/
