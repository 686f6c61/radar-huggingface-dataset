# shunmoridev/Qwen4-35B-A3B-DFlash2-OnPolicy-Distill

## Resumen

Qwen4-35B-A3B-DFlash2-OnPolicy-Distill es un drafter de decodificacion especulativa DFlash2 de longitud L=5, destilado on-policy y calibrado en confianza, para el modelo objetivo Qwen4-35B-A3B. Lo desarrolla el usuario independiente shunmoridev sobre el checkpoint base RadixArk/Qwen4-35B-A3B-Dflash2, y se distribuye bajo licencia Apache 2.0 en tres formatos sincronizados y bit-exactos: pesos BF16 en safetensors compatibles con Hugging Face, un adaptador LoRA puro de 19,2 MB y un pack cuantizado Q4_0 para el motor Strata.

El modelo no es un LLM generativo completo, sino un cabezal de borrador que propone tokens candidatos que el modelo objetivo verifica. Su relevancia reside en que acelera la inferencia del objetivo sin alterar la salida greedy: los benchmarks reportados muestran una ganancia geometrica de throughput de entre +0,923 % y +0,987 % en el motor Strata Q4_0 sobre una RTX 5090, con cero divergencia greedy en 735 comprobaciones acumuladas. Incorpora entrenamiento con cuantizacion (QAT en Q4/Q8) y una calibracion de temperatura en la normalizacion final.

El checkpoint ocupa 1,2 GB en el repositorio y el safetensors real contiene 395.158.784 parametros, muy por debajo de lo que sugiere el nombre "35B-A3B" (que se refiere al modelo objetivo, no al drafter). Los idiomas declarados son ingles y japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa DFlash2 (L=5) sobre transformer, con codebooks de selector congelados y LoRA en backbone y hidden_projection |
| Parametros totales | 395.158.784 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (pack Strata .df2p); entrenamiento QAT en Q4/Q8; pesos BF16 en safetensors |
| Idiomas soportados | en, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), LoRA adapter safetensors (19,2 MB), pack Strata .df2p (405,4 MB) |

## Arquitectura y entrenamiento

El modelo es un drafter especulativo DFlash2 de cinco pasos que se apoya en dos codebooks de selector (predecessor_codebook y successor_codebook) de 248K entradas cada uno, ambos congelados al 100 % y byte-identicos al checkpoint base. El entrenamiento aplica LoRA de rango 24 en el backbone y de rango 8 en candidate_selector.hidden_projection, bajo QAT en Q4/Q8, con una funcion de perdida que combina entropia cruzada dura a T=1.0, KL top-16 con el profesor a T=1.05, KL con prior de dominio y una guarda de confianza unilateral. Se entrenaron 5 epocas, seleccionando la epoca 3 como mejor. No se emplea perdida BCE sobre la probabilidad de victoria del selector, para evitar truncamientos prematuros de la puerta de confianza.

Los datos son completamente on-policy y sin dataset externo: 216 secuencias (192 de entrenamiento y 24 de validacion, 96.410 tokens de continuacion) generadas por el modelo objetivo Qwen4-35B-A3B en seis dominios equilibrados (ja_story, ja_tech, code, structured, en_chat, en_agent). Posteriormente se aplica un weight soup de factor 0,25 y una calibracion de temperatura en FP32 sobre norm.weight con alpha = 1.08. El profesor de generacion de datos corresponde a la cuantizacion Unsloth UD-Q4_K_XL, y el cuaderno de regeneracion usa el modelo FP8 oficial.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa del objetivo Qwen4-35B-A3B, con verificacion por el modelo grande.
- Prediccion de multiples tokens por paso (L=5) con calibracion de confianza por cadena.
- Soporte de decodificacion greedy bit-exacta respecto al objetivo (735/735 comprobaciones de oraculo coincidentes).
- Rendimiento medido en dominios de codigo, texto tecnico y narrativo en japones, chat y agentes en ingles, y estructuras JSON.
- Capacidades multilingues limitadas a ingles y japones.
- No soporta tool calling, vision, audio ni modo de razonamiento por si mismo: hereda el comportamiento del modelo objetivo que acelera.
- Integracion con el motor Strata (build con soporte de Qwen4 DFlash2) y con SGLang, referencia PyTorch DFlash2 y convertidores EXL3.

## Casos de uso

- Aceleracion de inferencia en produccion: desplegar el pack Q4_0 en Strata con `--spec 8 --draft-conf 0.45` para obtener ganancias de throughput de en torno al 1 % en el objetivo Qwen4-35B-A3B sin cambiar las salidas.
- Servicio de chat multiusuario: usar el drafter en un servidor con SGLang para reducir la latencia por token en conversaciones en ingles y japones, donde las pruebas reportan +0,93 % de mejora en chat estandar.
- Pipelines de agentes: integrar el drafter en flujos de agente estandar, donde las pruebas reportan +3,05 % a +3,82 % de throughput y +17 tokens aceptados.
- Generacion de codigo en produccion: emplear el adaptador LoRA sobre el checkpoint base para tareas de completado de codigo Python, con +0,959 % a +1,723 % de mejora medida en la sonda code_py.
- Investigacion en decodificacion especulativa: reutilizar el adaptador LoRA de 19,2 MB y los scripts de entrenamiento para reproducir el pipeline on-policy con QAT y estudiar la calibracion de confianza.
- Despliegue en hardware de consumo: el pack Q4_0 de 405,4 MB permite ejecutar el drafter junto al objetivo cuantizado en una unica GPU RTX 5090, como en la configuracion de referencia.
- Localizacion al japones: aprovechar las sondas ja_tech y ja_story (+2,3 % y +1,1 % a +2,4 %) para servicios de atencion o documentacion tecnica en japones.

## Benchmarks y rendimiento

Medidos en Strata Q4_0 sobre Windows 11 y RTX 5090 (limite de potencia fijo 402,50 W, Strata 0.1.74.2, objetivo Qwen4-35B-A3B UD-Q4_K_XL), con protocolo ABBA intercalado:

| Subconjunto de cabezales | Puerta ABBA | Geomean AB | Geomean BA | Geomean global | Ganancia aceptada (3 rep.) | Agente (tok/s) | Chat (tok/s) | Oraculo greedy |
|---|---|---:|---:|---:|---:|---|---|---|
| 74.919 tokens (por defecto) | PASS | +1,151 % | +0,695 % | +0,923 % | +21,5 (1459,5 a 1481,0) | +3,05 % (418 a 435) | +0,93 % | 240/240 |
| 106.299 tokens (empaquetado) | PASS | +0,313 % | +1,666 % | +0,987 % | +21,0 (1460,0 a 1481,0) | +3,82 % (418 a 435) | +0,94 % | 240/240 |

Resultados por sonda (74.919 / 106.299 cabezales): ja_tech +2,372 % / +2,354 %; ja_story +2,411 % / +1,101 %; code_py +0,959 % / +1,723 %; mixed_ja_code +0,137 % / +0,425 %; json_struct -1,219 % / -0,642 %. La auditoria independiente de Codex (gpt-6.2-sol, high) emitio veredicto APPROVE WITH MINOR CAVEATS. No se han publicado resultados de benchmarks en motores BF16 o no Strata.

## Requisitos de hardware

- VRAM estimada: el pack Q4_0 ocupa 405,4 MB y el adaptador LoRA 19,2 MB; el checkpoint BF16 completo pesa aproximadamente 1,2 GB. La VRAM total depende del modelo objetivo Qwen4-35B-A3B, no del drafter.
- GPU de referencia: NVIDIA RTX 5090 con limite de potencia de 402,50 W, configuracion validada en los benchmarks.
- Cabe en GPU de consumo: si, el drafter es ligero; el objetivo cuantizado UD-Q4_K_XL tambien se ejecuto en la RTX 5090 del banco de pruebas.
- Opciones de despliegue: motor Strata (build con PR #8211), SGLang, referencia PyTorch DFlash2, convertidores EXL3.
- Latencia y throughput: en agente estandar, 418 a 435 tok/s; en chat estandar, mejora de +0,93 % a +0,94 %; ganancia global de geomean entre +0,923 % y +0,987 %.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DFlash2-OnPolicy-Distill | 395 M (drafter) | no disponible | Destilacion on-policy + QAT, drafter especulativo | Apache 2.0 | Hugging Face, Strata |
| RadixArk/Qwen4-35B-A3B-Dflash2 (base) | no disponible | no disponible | Drafter DFlash2 original | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (objetivo) | 35B totales, A3B activos | no disponible | LLM MoE generativo | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros drafters especulativos en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere un build de Strata que incluya el PR #8211; el main upstream a fecha 2026-12-08 no soporta Qwen4 DFlash2.
- Solo acelera el objetivo Qwen4-35B-A3B; no es utilizable como modelo generativo autonomo.
- Idiomas limitados a ingles y japones; el rendimiento en otros idiomas no esta documentado.
- La sonda json_struct muestra degradacion (-1,219 % y -0,642 %), por lo que la ganancia no es uniforme en todos los dominios.
- Las ganancias de throughput son modestas (en torno al 1 % global) y dependen de la puerta de confianza y del motor; no se han medido en BF16 ni en motores sin gating.
- Riesgo de alucinacion y sesgos: heredados del modelo objetivo y de los datos on-policy generados por el profesor; no se documentan evaluaciones de sesgo.
- Licencia Apache 2.0 permite uso comercial, pero los pesos derivan de RadixArk y el profesor de Qwen/Alibaba Cloud, ambos bajo Apache 2.0; conviene revisar las condiciones de atribucion.
- La validacion se limita a 24 secuencias de validacion y 5 sondas mixtas, lo que reduce la cobertura estadistica.

## Enlaces

- Hugging Face: https://huggingface.co/shunmoridev/Qwen4-35B-A3B-DFlash2-OnPolicy-Distill
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo objetivo FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Cuantizacion Unsloth UD-Q4_K_XL: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/85a51187d937d87d799be9a10fa30732ee31432c/UD-Q4_K_XL
- Strata PR #8211: https://github.com/Niko1221/Strata/pull/8211
