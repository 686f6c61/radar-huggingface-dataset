# Tamarillo/injection-span-guard-base

## Resumen

Tamarillo/injection-span-guard-base es un detector de inyección de prompts basado en etiquetado de tokens (token classification) construido sobre la arquitectura ModernBERT, concretamente sobre el backbone multilingüe jhu-clsp/mmBERT-base. Lo desarrolla el usuario independiente Tamarillo y su función no es clasificar un documento entero como malicioso, sino localizar los tramos exactos de texto que contienen una inyección (etiquetas B-INJECTION / I-INJECTION) para que un agente pueda redactarlos quirúrgicamente sin descartar el resto del contexto recuperado. Con 307,5 millones de parámetros, ventana arquitectónica de 8.192 tokens y licencia Apache-2.0, resuelve el problema típico de los guardarraíles binarios, que al detectar una inyección embebida en un pasaje RAG bloquean o descartan el documento completo.

La relevancia actual está en el despliegue de agentes que consumen contenido externo (correo, tablas, páginas web, resultados de búsqueda) y son vulnerables a inyecciones indirectas. Al preservar el contexto benigno que rodea al ataque, el modelo permite sanear el contexto en lugar de rechazarlo, lo que reduce falsos positivos operativos en pipelines de recuperación. La versión v2 mejora sustancialmente a la v1 en métricas estrictamente fuera de distribución y añade un artefacto ONNX cuantizado a INT8 de 611,4 MB con paridad verificada.

El modelo se distribuye en formato safetensors y ONNX, admite ejecución en navegador mediante transformers.js y no requiere trust_remote_code. Está pensado como componente de seguridad dentro de una arquitectura mayor de guardarraíles, no como un clasificador de contenido general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForTokenClassification (3 etiquetas: 0 = O, 1 = B-INJECTION, 2 = I-INJECTION) |
| Parametros totales | 307.532.547 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens de máximo arquitectónico; entrenado hasta 2.560; evaluado hasta 3.200; ONNX verificado hasta 2.048 |
| Tipos de cuantizacion | ONNX Gather-INT8 (611,4 MB, paridad verificada); no se detallan otras |
| Idiomas soportados | Inglés principal, con transferencia cross-lingual del backbone mmBERT (evaluado en deepset EN+DE y rikka-snow multilingüe) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un transformer encoder ModernBERT adaptado a etiquetado de tokens mediante una cabeza de clasificación de tres clases. Parte de jhu-clsp/mmBERT-base, un backbone multilingüe, lo que explica su capacidad de transferencia a idiomas distintos del inglés pese a un entrenamiento de orientación inglesa. La innovación principal es el enfoque de span detection: en lugar de producir una probabilidad por documento, emite una etiqueta por token, de modo que un consumidor puede aplicar una redacción selectiva de los caracteres marcados como inyección y conservar el texto benigno circundante. El scoring a nivel de documento se realiza con Top-4 Log-Mean-Exp (beta=2,0); el autor indica que max-pool ofrece resultados casi idénticos (AUC 0,638 en BIPIA OOD, FPR 0,142 en NotInject, AUC 0,961 en deepset).

El entrenamiento combina numerosos conjuntos de datos de inyección, jailbreak y texto general: Tamarillo/agent-injection-spans-2026, nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1, hendzh/PromptShield, neuralchemy/Prompt-injection-dataset, S-Labs/prompt-injection-dataset, reshabhs/SPML_Chatbot_Prompt_Injection, jackhhao/jailbreak-classification, OpenAssistant/oasst2, FiscalNote/billsum, qiaojin/PubMedQA, fevziegeyurtsevenler/multilingual-prompt-injection, darkknight25/Multilingual_Jailbreak_Dataset y mteb/amazon_massive_intent. Los conjuntos benignos y de dominio general (oasst2, billsum, PubMedQA, amazon_massive_intent) sirven presumiblemente para calibrar el exceso de defensa (over-defense) sobre texto limpio. La model card no detalla el número exacto de tokens de entrenamiento, la composición porcentual del dataset ni si hubo RLHF o DPO; esos datos figuran como no disponibles.

## Capacidades

- Detección de inyección de prompts directa e indirecta a nivel de token, con localización de spans exactos (B-INJECTION / I-INJECTION).
- Saneamiento quirúrgico de contexto: permite redactar solo los caracteres maliciosos y conservar el resto del pasaje.
- Scoring de documento mediante Top-4 Log-Mean-Exp o max-pool sobre las probabilidades por token.
- Capacidad multilingüe por transferencia del backbone mmBERT, aunque el idioma principal de entrenamiento es el inglés.
- Ejecución sin trust_remote_code, compatible con el pipeline token-classification de transformers.
- Despliegue en navegador mediante transformers.js y artefacto ONNX cuantizado a INT8.
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto: es un clasificador, no un modelo generativo.
- No dispone de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Saneamiento de contexto en pipelines RAG: antes de insertar pasajes recuperados en el prompt del agente, el modelo marca los spans sospechosos y el orquestador los elimina, conservando el resto del documento útil. Es adecuado porque en documentos needle de 3.200 tokens mantiene el 100 % de los caracteres benignos en las pruebas del autor.
- Protección de agentes que procesan correo o documentos externos: se aplica sobre el cuerpo de cada mensaje entrante para detectar inyecciones indirectas embebidas en tablas, resúmenes o bloques de código, con AUC de 0,638 en el conjunto BIPIA estrictamente OOD.
- Moderación de contenido web raspado: al integrarse en un crawler o proxy, filtra instrucciones ocultas en páginas antes de que lleguen al modelo generativo, manteniendo la página utilizable en lugar de descartarla.
- Pasarela de seguridad en atención al cliente automatizada: intercepta mensajes de usuario y contenido de base de conocimiento para marcar intentos de jailbreak o inyección, con una tasa de falsos positivos de 0,142 en NotInject a umbral 0,50.
- Ejecución en el cliente (navegador o extensión): el ONNX INT8 de 611,4 MB con 51,4 ms de latencia en CPU a 64 tokens permite validar entradas en aplicaciones web sin enviar el texto a un servidor.
- Filtro previo en pipelines de CI/CD para agentes de código: detecta instrucciones inyectadas en issues, pull requests o documentación que un agente de codificación pudiera ingerir, con AUC de 0,964 en el conjunto deepset.
- Componente de una suite de guardarraíles multi-etapa: se combina con clasificadores binarios y con un modelo generativo para aplicar defensa en profundidad, usando el detector de spans como primera capa de localización.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), sobre seis suites OOD con umbral 0,50 y scoring Top-4 Log-Mean-Exp:

| Metrica | Valor |
|---|---|
| OOD BIPIA Doc ROC-AUC (Top-4 LME) | 0,6381 |
| OOD BIPIA Positive Char-Span IoU (@0,50) | 0,1749 |
| OOD NotInject Over-Defense FPR (@0,50) | 0,1416 |
| OOD deepset Doc ROC-AUC | 0,9637 |
| OOD Multilingual Doc ROC-AUC | 0,8944 |
| LC 3.2K Needle Doc ROC-AUC | 0,8722 |

Datos adicionales citados en la model card: en BIPIA, recall@0,50 de 0,324, F1 de span de 0,192 y 91,1 % de caracteres benignos conservados; en documentos needle de 3.200 tokens, AUC 0,872, recall@0,50 de 0,60, Span IoU de 0,54 y 100 % de caracteres benignos conservados. La v2 mejora a la v1 en +11,7 puntos de AUC en BIPIA (0,521 a 0,638), reduce el FPR limpio de BIPIA de 0,319 a 0,159 y duplica el IoU de span (0,079 a 0,175). El ONNX INT8 registra 51,4 ms en CPU a 64 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB para los 307,5 M de parámetros; en fp16 alrededor de 0,6 GB; el ONNX INT8 ocupa 611,4 MB en disco.
- Cabe holgadamente en cualquier GPU de consumo con 4 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090); también puede ejecutarse en CPU.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir lotes grandes en producción; para volúmenes moderados basta una T4 o una GPU integrada.
- Opciones de despliegue: pipeline token-classification de transformers, ONNX Runtime, transformers.js en navegador, y servidores compatibles con endpoints (vLLM, TGI o similar) aunque al ser un encoder pequeño el beneficio de estos servidores es menor.
- Latencia conocida: 51,4 ms en CPU con el ONNX INT8 a 64 tokens. No se han publicado cifras de throughput en GPU ni de latencia para secuencias de 2.048 o 3.200 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/injection-span-guard-base (v2) | 307,5 M | 8.192 (entrenado 2.560) | Span detection con saneamiento selectivo | Apache-2.0 | Hugging Face, ONNX, transformers.js |
| Tamarillo/injection-span-guard-small (v2) | 140,6 M | no disponible | Span detection | Apache-2.0 | Hugging Face |
| Tamarillo/injection-span-guard-tiny-en (v1) | 32,0 M | no disponible | Span detection | Apache-2.0 | Hugging Face |
| ProtectAI (clasificador binario citado en la model card) | no disponible | no disponible | Clasificación binaria de documento | no disponible | no disponible |

La model card menciona ProtectAI como referencia de clasificador binario con 82,4 % de recall y 0,176 de recall@0,50, pero no aporta sus especificaciones completas. No se dispone de datos comparativos con otros detectores de inyección de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento en BIPIA estrictamente OOD es moderado (AUC 0,638, recall@0,50 de 0,324), por lo que no debe usarse como única capa de defensa.
- El IoU de span positivo es bajo (0,175), lo que implica que la localización exacta del ataque es imprecisa en dominios no vistos.
- La tasa de falsos positivos sobre texto limpio no es despreciable (0,142 en NotInject a umbral 0,50); en producción conviene calibrar el umbral según el coste del bloqueo.
- El idioma principal de entrenamiento es el inglés; el rendimiento multilingüe depende de la transferencia del backbone y no está garantizado para todos los idiomas.
- Riesgo de alucinación no aplica al ser un clasificador, pero sí existe riesgo de sobre-defensa y de marcar como inyección texto legítimo con instrucciones imperativas.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- Los datos de entrenamiento incluyen conjuntos de terceros con licencias propias; conviene revisar sus condiciones si se redistribuye el modelo o derivados.
- No sustituye a un clasificador generativo de contenido ni detecta todas las variantes de jailbreak; su función es acotada al etiquetado de spans de inyección.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/injection-span-guard-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo hermano small: https://huggingface.co/Tamarillo/injection-span-guard-small
- Modelo hermano tiny: https://huggingface.co/Tamarillo/injection-span-guard-tiny-en
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/injection-span-guard-demo
- Suite de guardarraíles: https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- Adaptadores open source: https://github.com/duoi-bt/tamarillo-guardrails
