# zooai/zen7-cyber-35b-a3b-mlx-4bit

## Resumen

Zen 7 Cyber 35B-A3B MLX 4-bit es una distribucion cuantizada en 4 bits para Apple Silicon del especialista en ciberseguridad defensiva de la familia Zen 7, publicada por zooai como edicion de la Zoo Labs Foundation. Se presenta como un derivado (finetune) del maestro canonico `zenlm/zen7-cyber-35b-a3b-mlx-4bit`, orientado a investigacion abierta (DeAI/DeSci) y a su uso en el ecosistema `zoo.network`.

Tecnicamente es un transformer hibrido con mezcla de expertos (MoE): 40 capas, 8 expertos enrutados por token de un total de 256, y pesos de recurrencia adicionales. La configuracion MLX asigna 4 bits a 586 modulos indexados y 8 bits a 76, siempre con grupos de 64. El repositorio ocupa 31,4 GB repartidos en 7 shards de pesos mas archivos complementarios.

Su relevancia es acotada pero concreta: cubre una tarea especializada (AppSec y ciberseguridad defensiva) con licencia Apache-2.0 y empaquetado nativo para MLX, lo que permite ejecutarlo en equipos Apple Silicon. No obstante, la propia model card advierte de que no acompaña ningun informe de benchmarks y de que el manifiesto de release no coincide con los checksums actuales de `config.json` y `tokenizer_config.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con MoE (tag `qwen4_moe`); pesos de recurrencia adicionales |
| Parametros totales | No disponible de forma verificada; el repo declara 31,4 GB de pesos (7 shards) |
| Parametros activos | No disponible; la config enruta 8 de 256 expertos por token |
| Longitud de contexto | 1.048.576 posiciones (limite de configuracion) |
| Tipos de cuantizacion | MLX: 4 bits (586 modulos) y 8 bits (76 modulos), grupos de 64 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 7 shards; 2.271 tensores indexados |

## Arquitectura y entrenamiento

La configuracion Zen 7 Hybrid MoE especifica 40 capas, 8 expertos enrutados por token sobre 256 disponibles, `ple_layer_ids = [2]` y un limite de 1.048.576 posiciones. El paquete especialista registra 57 tensores fusionados y el index de tensores mapea 2.271 nombres a 7 shards (31.391.799.481 bytes); los pesos de recurrencia en `extras/zen7_loop_weights.safetensors` anaden 24.549.824 bytes adicionales. La cuantizacion MLX combina 4 y 8 bits con grupos de 64.

La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si hubo RLHF, DPO u otro ajuste por preferencias. Tampoco describe innovaciones de inferencia como decodificacion especulativa. El modelo se declara un finetune de `zenlm/zen7-cyber-35b-a3b-mlx-4bit`, que a su vez aparece vinculado a `zenlm/zen7-35b-a3b`, con etiqueta de release `v20261222-v2g-hardortho-a085`.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`).
- Especializacion en ciberseguridad defensiva y AppSec, segun los tags del autor (`cybersecurity`, `appsec`).
- Soporte de pesos de recurrencia (recurrence weights), momento de atencion o memoria recurrente segun el diseno Zen 7.
- Capacidad de mezcla de expertos con enrutado disperso (8/256 expertos por token).
- Ventana de configuracion de hasta 1.048.576 posiciones, aunque la propia tarjeta advierte de que ese limite no garantiza calidad de recuperacion en toda la longitud.
- Multilingue: no; solo ingles declarado.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Modo de razonamiento extendido (thinking): no disponible.
- Vision, audio y otras modalidades: no disponibles.

## Casos de uso

- Revision de codigo de seguridad en pipelines: el modelo puede integrarse en flujos de PR para señalar patrones inseguros en lenguajes web, aprovechando su especializacion en AppSec y su ventana de contexto larga para revisar diffs extensos.
- Triaje de alertas SAST/DAST: clasificar falsos positivos y priorizar hallazgos en ingles tecnico, con inferencia local en Apple Silicon.
- Analisis de trazas y logs: procesar cadenas de logs o salidas de herramientas para resumir indicios de compromiso, con el limite prudente de que la ventana de 1M no garantiza recuerdo fiable.
- Generacion de reglas y firmas (YARA, expresiones de deteccion) como asistente de redaccion, revisado siempre por un analista humano antes de produccion.
- Formacion y simulacion: generar escenarios de phishing o ejercicios de tabla blanca con fines formativos, con la advertencia de revisar el contenido por sesgo o alucinacion.
- Asistente de documentacion de seguridad: explicar politicas, guias de hardening y controles (CIS, OWASP) en ingles para equipos tecnicos.
- Inferencia privada en portatil: al estar en formato MLX y 4 bits, permite prototipar sin enviar datos sensibles a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica explicitamente que no acompaña informe de benchmarks al paquete de pesos y que la certificacion de formato emparejado no esta verificada.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 31,4 GB de pesos en disco (7 shards) mas los pesos de recurrencia, por lo que se necesita al menos ~32-40 GB de memoria unificada disponible para cargar el modelo en MLX.
- GPU recomendadas: equipos Apple Silicon con memoria unificada alta (M2/M3/M4 Max y Ultra); el resto de GPU no esta cubierto por MLX de forma nativa.
- ¿Cabe en GPU de consumo? En Apple Silicon de gama alta (>= 36-64 GB unificados) si; en GPU consumer tipo RTX 4090 (24 GB) no es viable sin mayor cuantizacion no incluye este repo.
- Despliegue: libreria MLX (formato nativo safetensors de MLX). Para vLLM, llama.cpp, Ollama o TGI no hay pesos publicados en este repo, aunque el modelo base general podria convertirse (no documentado).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zooai/zen7-cyber-35b-a3b-mlx-4bit (este) | 35B-A3B (declarado) | 1.048.576 posiciones | No disponibles | Apache-2.0 | MLX 4-bit, 31,4 GB |
| zenlm/zen7-cyber-35b-a3b-mlx-4bit (maestro) | 35B-A3B | No disponible | No disponibles | Apache-2.0 | MLX, fuente canonica |
| zenlm/zen7-35b-a3b | 35B-A3B | No disponible | No disponibles | No disponible en la informacion | Repo de modelos Zen 7 |

No se han encontrado en la informacion proporcionada otros modelos especializados en ciberseguridad comparables con datos de rendimiento publicados. La comparativa queda limitada a los modelos de la propia familia Zen 7.

## Limitaciones y advertencias

- La model card advierte de que el manifiesto de release no coincide con los checksums actuales de `config.json` y `tokenizer_config.json`, lo que impide vincular los archivos publicados al sello de release.
- No hay informes de benchmarks ni evaluaciones de seguridad publicadas; cualquier uso en produccion debe ir precedido de evaluacion propia.
- El limite de contexto de 1.048.576 posiciones no implica calidad de recuperacion en toda la longitud; la tarjeta lo señala expresamente.
- Solo ingles; no hay cobertura multilingue declarada, lo que limita su uso en castellano.
- Riesgo de alucinacion comun en modelos generativos; en un dominio como ciberseguridad, puede inventar vulnerabilidades, reglas o referencias (CVE, etc.) que deben verificarse manualmente.
- Sesgos: no se documentan sesgos concretos; no disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion con atribucion; conviene revisar NOTICE y la distribucion Zoo Labs Foundation para condiciones de atribucion adicionales.
- Paquete optimizado para MLX/Apple Silicon; no certificado para formatos emparejados y sin pesos GGUF o vLLM publicados.

## Enlaces

- Hugging Face: https://huggingface.co/zooai/zen7-cyber-35b-a3b-mlx-4bit
- Modelo maestro: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-mlx-4bit
- Modelo base general: https://huggingface.co/zenlm/zen7-35b-a3b
- Checksums: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-mlx-4bit/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-mlx-4bit/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-mlx-4bit/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Red de investigacion: https://zoo.network
