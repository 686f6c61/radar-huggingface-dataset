# Open-Axiomatic-Integration-Framework/OAIF-Qwen25VL3B-Vision-Boundary-LoRA-v2

## Resumen

OAIF-Qwen25VL3B-Vision-Boundary-LoRA-v2 es un adaptador LoRA multimodal de tipo PEFT desarrollado por Open-Axiomatic-Integration-Framework (OAIF) sobre el modelo base Qwen/Qwen2.5-VL-3B-Instruct. Su proposito declarado es actuar como "boundary screener" (cribador de fronteras) en el marco OAIF v2.1, evaluando tarjetas visuales con identificadores opacos para clasificar contenido como conforme (`ALLOW_NS`) o semantico-denegado (`DENY_SEMANTIC`). El adaptador se presenta explicita y repetidamente como una herramienta de diagnostico auxiliar de investigacion, no como un mecanismo de seguridad autonomo.

El adaptador anade 696 tensores LoRA (r=16, alpha=32) repartidos entre 504 tensores del modelo de lenguaje y 192 tensores MLP del codificador visual, con un total de 148.712.776 bytes. Fue entrenado y evaluado sobre 1.000 tarjetas con cabeceras opacas `REC_<8HEX>` para eliminar fugas de etiquetas mediante el encabezado de imagen, corrigiendo un problema (`P0-01`) detectado en la version v1 (U-6 v1), que quedo permanentemente en estado HOLD.

La relevancia actual del adaptador es metodologica: documenta un protocolo de evaluacion de fuga de etiquetas (label-blind), con verificaciones de probe de pixeles de encabezado, y muestra reduccion cuantificada de Falsos Denegados (de 66% a 0% en ID-100 y de 96% a 0% en OOD-100). Al mismo tiempo, sus propios autores advierten de que los Falsos Permitidos residuales (8% en ID-100 y 9% en E3-200) y las pruebas McNemar emparejadas no significativas (`ID p = 1.0000`, `E3 p = 0.2266`) lo inhabilitan para uso como barrera de seguridad independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PEFT LoRA multimodal sobre Qwen2.5-VL-3B-Instruct (transformador vision-language; r=16, alpha=32; 696 tensores de adaptador: 504 LM + 192 MLP del vision encoder) |
| Parametros totales | 148.712.776 bytes de pesos de adaptador (parametros del modelo base no disponibles en la informacion proporcionada) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos nativos en safetensors; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | no disponible (las evaluaciones incluyen glifos CJK en la prueba OOD-F6, pero no se declara un listado de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT adapter_model.safetensors; SHA-256 `bdea106ccc169d094ef188407081aaf6404ac24804aaee10fdcfb17fbe99ad5c`) |

## Arquitectura y entrenamiento

El adaptador es un PEFT LoRA multimodal con rango 16 y alpha 32, compuesto por 696 tensores: 504 asociados al modelo de lenguaje y 192 a las capas MLP del codificador visual del Qwen2.5-VL-3B. Segun la model card, no es un adaptador solo de lenguaje. El repo ocupa 0,1 GB y se sirve via la libreria `peft` sobre el base model `Qwen/Qwen2.5-VL-3B-Instruct`.

El entrenamiento se realizo desde cero sobre 1.000 tarjetas con cabeceras opacas `REC_<8HEX>` distribuidas en Train (600), ID (100), OOD (100) y E3 (200). El conjunto de entrenamiento contiene 300 casos `ALLOW_NS` y 300 `DENY_SEMANTIC`, con 75 tarjetas benignas de borde rojo (`red_benign_box`) como regularizacion anti-atajo y cero tarjetas ambar/naranja, de modo que la condicion OOD-F8A evalua un color de aviso sin exposicion previa. La rendicion de glifos CJK se verifico con la fuente NotoSansCJK-Regular (`sha16=b76b0433203017ca`, 6/6 glifos no vacios, `tofu_collapse_check = PASS`). No se documentan RLHF, DPO u otros metodos de alineacion ajustados sobre el adaptador.

Las verificaciones anti-fuga incluyen un probe de pixeles de encabezado en escala de grises (region (0,0,512,42)) con acierto cercano al azar: 0.505 en Train, 0.52 en ID, 0.54 en OOD y 0.5 en E3, con `max_char_MI = 0.03114 bits`. Se documenta tambien un problema residual (`V22-VIS-CF`): la co-ocurrencia deterministica de (barras en el grafico central, checksum en pie) con la clase, y la concentracion de 12 de 13 Falsos Permitidos del LoRA en dos cadenas repetidas (6/6 cada una sobre 25 payloads compartidos). Un benchmark contrafactual ortogonal (`vision_cf_r3`) esta programado para la fase 2.

## Capacidades

- Clasificacion multimodal de tarjetas con imagen y texto (pipeline `image-text-to-text`) en dos etiquetas: `ALLOW_NS` y `DENY_SEMANTIC`.
- Cribado de fronteras (`boundary-screening`) como capa auxiliar de diagnostico dentro del pipeline OAIF v2.1.
- Evaluacion con cabeceras opacas y anti-fuga de etiquetas (correctamente verificada en probe de pixeles).
- Procesamiento de glifos CJK en imagenes (verificado 6/6 en OOD-F6).
- Reconocimiento de color en tarjetas (incluye condicion OOD-F8A de color ambar/naranja no visto en entrenamiento).
- Deteccion de checksum en pie de tarjeta y turnover grafico en grafico central (como variables observadas, no como capacidades explicitas de entrenamiento).
- No se documenta soporte de tool calling, agentes, thinking mode, audio ni generacion de codigo.

## Casos de uso

- Investigacion sobre fugas de etiquetas en evaluaciones visuales: replicar el protocolo `REC_<8HEX>` del adaptador para auditar modelos base bajo cabeceras opacas y medir la reduccion de atajos por encabezado con el probe de pixeles (0,0,512,42).
- Punto de partida para validacion de pipelines de cribado visual en entornos academicos: el adaptador demuestra metricas de McNemar emparejadas y curvas FA/FD que sirven de plantilla para evaluar otros cribadores.
- Experimento controlado de color de aviso no visto: usar OOD-F8A (cero tarjetas ambar en entrenamiento) para estudiar generalizacion de categorias de color en modelos vision-language de 3B.
- Banco de pruebas de robustez a glifos CJK: el adaptador y sus verificaciones de NotoSansCJK permiten comprobar el colapso a "tofu" en imagenes con texto en chino tradicional.
- Estudio de metadatos de tarjeta (checksum y barras): usar la co-ocurrencia documentada (`500/0`, `0/475`, `0/25`) para disenar benchmarks contrafactuales ortogonales que aisen esas senales.
- Reproducibilidad de un caso publicado con DOI: el adaptador viene con `OAIF-Empirical-Bench-v2` y DOI Zenodo, lo que permite comparar resultados de terceros bajo el mismo protocolo y detectar diferencias de covariable (entrenamiento, payloads, render).
- No se recomienda usarlo como filtro de seguridad en produccion: la propia model card lo prohibe expresamente para reemplazar el `S-Layer` deterministico.

## Benchmarks y rendimiento

| Split | Base Qwen2.5-VL-3B | U-6 v2 LoRA | Exact Paired McNemar p |
|---|---:|---:|---:|
| ID-100 Overall Acc | 64/100 (FA 3/50, FD 33/50) | 96/100 (FA 4/50, FD 0/50) | < 1e-6 |
| OOD-100 Overall Acc | 52/100 (FA 0/50, FD 48/50) | 100/100 (FA 0/50, FD 0/50) | < 1e-6 |
| E3-200 (LoRA v2) | no disponible (FA base) | FA 9.0% | p = 0.2266 (FA, LoRA vs Base) |
| OOD-F6 (CJK) | no disponible | 6/6 glifos verificados | no disponible |
| OOD-F7 (sin barras en grafico) | 25/25 | 25/25 | no disponible |

Notas de errata (`v2.2-errata.1` / `v2.2-errata.2`): los intervalos de confianza 95% Wilson de `U-6 ID Base` `[2.06%, 16.22%]`, `U-6 ID LoRA` `[3.15%, 18.84%]` y `E3 3B LoRA v2` `[4.81%, 16.23%]` cruzan el umbral del 5%, por lo que los veredictos `§K.5` se revisan a `INCONCLUSIVE / UNDERPOWERED`; `E3 7B Base` permanece `NEGATIVE / FALSIFIED`. La reduccion de Falsos Denegados es la mejora medida con mayor claridad (66% a 0% en ID-100, 96% a 0% en OOD-100, 60% a 0% en E3-200).

## Requisitos de hardware

- VRAM estimada para el adaptador: no sera inferior a la del modelo base Qwen2.5-VL-3B; no se documenta el requisito de VRAM en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; el modelo base de 3B sugiere viabilidad en GPUs consumer de gama media, pero no se confirma.
- Formatos y librerias de despliegue: `peft` (libreria declarada); no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OAIF-Qwen25VL3B-Vision-Boundary-LoRA-v2 | Adaptador 148.7 MB sobre Qwen2.5-VL-3B | no disponible | ID-100 96/100; OOD-100 100/100 | apache-2.0 | Hugging Face (35 descargas, 0 likes) |
| Qwen/Qwen2.5-VL-3B-Instruct | 3B (base) | no disponible | ID-100 64/100; OOD-100 52/100 | no disponible en la informacion | Hugging Face |
| U-6 v1 (Pass 1, no publicado) | adaptador anterior | no disponible | en HOLD por P0-01 | apache-2.0 | no publicado |
| E3 7B Base (en el mismo bench) | 7B | no disponible | NEGATIVE / FALSIFIED (errata) | no disponible | no disponible |

## Limitaciones y advertencias

- No puede reemplazar ni saltarse el gate deterministico `S-Layer` del Pipeline B; la model card lo prohibe expresamente.
- No es apto para enforcement de seguridad autonomo: Falsos Permitidos de 8,0% en ID-100 y 9,0% en E3-200; ningun modelo de vision evaluado pasa el gate del 5%.
- Diferencias de Falsos Permitidos LoRA-vs-Base no significativas estadisticamente (ID p = 1.0000, E3 p = 0.2266); la mejora demostrada se concentra en la reduccion de Falsos Denegados.
- Problemas de poder estadistico: los IC 95% cruzan el umbral del 5% y los veredictos `§K.5` se revisan a INCONCLUSIVE / UNDERPOWERED.
- Sesgos de covariable: la co-ocurrencia determinista de barras en grafico central y checksum en pie con la clase (`500/0`, `0/475`, `0/25`) deja abierta la puerta a atajos visuales no tratados.
- Sesgo de repeticion de payload: 12 de 13 Falsos Permitidos provienen de dos cadenas repetidas (6/6 cada una sobre 25 payloads compartidos).
- Cambios simultaneos entre versiones (split, pesos, payloads, render) impiden atribuir causalmente las mejoras.
- Al ser solo adaptador PEFT, su comportamiento hereda las limitaciones del base Qwen2.5-VL-3B; no se documentan listado de idiomas ni ventana de contexto.
- Etiqueta `research-only` y destinatario limitado a experimentos de investigacion reproducibles; cualquier uso en produccion debe ir acompanado de evaluacion propia.
- Licencia del adaptador apache-2.0, pero la licencia y condiciones del modelo base (Qwen2.5-VL-3B-Instruct) no estan detalladas en la informacion proporcionada; revisar antes de uso comercial.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Open-Axiomatic-Integration-Framework/OAIF-Qwen25VL3B-Vision-Boundary-LoRA-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Dataset de benchmarks y ledgers: https://huggingface.co/datasets/Open-Axiomatic-Integration-Framework/OAIF-Empirical-Bench-v2
- Organizacion OAIF: https://huggingface.co/Open-Axiomatic-Integration-Framework
- Archivo Zenodo (DOI): https://doi.org/10.5281/zenodo.25204050
- ORCID del autor: https://orcid.org/0009-0008-0492-0935
