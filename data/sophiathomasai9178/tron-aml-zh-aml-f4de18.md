# sophiathomasai9178/tron-aml-zh-aml-f4de18

## Resumen

El repositorio `sophiathomasai9178/tron-aml-zh-aml-f4de18` no contiene un modelo de lenguaje ni pesos de red neuronal: es una model card en chino que documenta una guia de referencia para una herramienta web de analisis de direcciones TRON y puntuacion de riesgo AML sobre USDT TRC-20. El autor publica bajo licencia MIT y etiqueta el contenido con terminos como `tron`, `trc20`, `usdt`, `address-verification`, `smart-contract-audit` y `token-approvals`, pero no se acompana de ningun artefacto de inferencia (safetensors, GGUF ni configuracion de arquitectura).

El contenido describe un flujo de solo lectura sobre el libro publico de TRON: verificacion de formato Base58 con prefijo T (34 caracteres), estado de activacion de la cuenta, saldo de TRX, recursos de energia y ancho de banda, revision de aprobaciones de gasto de contratos TRC-20, deteccion de estructuras multifirma y una puntuacion de riesgo AML basada en etiquetas de alto riesgo y entidades sancionadas. Todo ello se ofrece a traves de un sitio externo (`tronaddrcheck.com`), sin conexion de clave privada ni firma de transacciones.

Su relevancia practica es limitada desde el punto de vista de IA open source: no hay pipeline declarado, cero descargas y cero likes en el momento de la consulta, y el repositorio funciona como material promocional o de documentacion de un servicio, no como un modelo evaluable. Para un desarrollador o investigador que busque un modelo desplegable, este identificador no aporta pesos ni API de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no contiene un modelo de red neuronal; es una guia de referencia de una herramienta de analisis blockchain) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (`zh`) |
| Licencia | MIT |
| Formato de pesos | No disponible (no se publican pesos; el repositorio solo contiene la model card) |

## Arquitectura y entrenamiento

No se describe ninguna arquitectura de modelo en la informacion disponible. El contenido de la model card corresponde a la especificacion funcional de una herramienta de consulta sobre el libro publico de TRON: lectura de estado de cuenta, recursos de red (energia, ancho de banda, TRX), aprobaciones de contratos TRC-20, estructuras multifirma y puntuacion de riesgo AML. No se mencionan datos de entrenamiento, numero de tokens, composicion del dataset, tecnicas de ajuste (RLHF, DPO) ni innovaciones de inferencia como decodificacion especulativa o atencion lineal.

Tampoco se documenta ningun proceso de entrenamiento supervisado ni de evaluacion de riesgo con conjuntos de datos etiquetados. La metodologia de puntuacion AML se presenta de forma cualitativa ("analisis de la correlacion on-chain con etiquetas de alto riesgo, entidades sancionadas y flujos de fondos anomalos"), sin especificar fuentes de etiquetas, umbrales ni metricas de precision o recall.

## Capacidades

- Verificacion de formato de direccion TRON: valida direcciones Base58 con prefijo T de 34 caracteres.
- Consulta del estado de activacion de la cuenta en el libro publico de TRON.
- Lectura de saldo de TRX y de recursos de red (energia y ancho de banda).
- Puntuacion de riesgo AML para direcciones y USDT TRC-20, con correlacion con etiquetas de alto riesgo y entidades sancionadas.
- Listado de aprobaciones de gasto de contratos TRC-20 vigentes, con marcado de permisos de cantidad ilimitada.
- Deteccion de estructuras multifirma y cambios de permisos activos en la cuenta.
- Operacion de solo lectura: no solicita ni procesa claves privadas ni frases mnemonicas.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.

## Casos de uso

- Verificacion previa a una transferencia P2P u OTC: antes de enviar o recibir USDT TRC-20, el usuario consulta el estado de activacion, los recursos disponibles y la puntuacion AML de la contraparte para reducir el riesgo de que los fondos queden bloqueados por controles de cumplimiento al llegar a un exchange.
- Revision de aprobaciones ilimitadas de TRC-20: el usuario lista las autorizaciones de gasto vigentes de su direccion y detecta contratos con permisos sin limite para revocarlos desde su billetera, mitigando el riesgo de drenaje por contratos vulnerables o abandonados.
- Comprobacion de recursos antes de una transaccion: se consultan energia y ancho de banda para estimar si la operacion requiere quemar TRX adicional, evitando transacciones fallidas por falta de recursos.
- Deteccion de cambios de permisos y multifirma: se revisa si la cuenta ha sido reconfigurada con multifirma o permisos activos anadidos, lo que ayuda a detectar tomas de control maliciosas o trampas de direcciones falsificadas.
- Triaje preliminar en flujos de cumplimiento: un analista puede usar la puntuacion de riesgo como primera criba sobre direcciones candidatas antes de escalar a una herramienta de analisis blockchain con trazabilidad completa.
- Educacion y documentacion interna: el material sirve como referencia en chino para equipos que necesitan explicar que dimensiones revisar antes de operar con USDT TRC-20, sin exponer credenciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de precision, recall, AUC ni tasas de falsos positivos para la puntuacion AML, ni evaluaciones comparativas frente a otros proveedores de analisis de riesgo.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el repositorio no publica pesos ni requiere GPU.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: no disponible; no hay artefactos para vLLM, llama.cpp, Ollama ni TGI. El acceso al servicio descrito se realiza mediante el sitio web externo indicado en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican modelos comparables en la informacion proporcionada, ya que el repositorio no contiene un modelo de lenguaje ni un sistema de IA desplegable, sino documentacion de una herramienta de consulta blockchain.

| Criterio | Este repositorio | Alternativas comparables |
|---|---|---|
| Tipo de artefacto | Model card de guia de referencia | No disponible |
| Parametros | No disponible | No disponible |
| Contexto | No disponible | No disponible |
| Licencia | MIT | No disponible |
| Pesos publicados | No | No disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni codigo de inferencia: no puede desplegarse como modelo en produccion.
- Cero descargas y cero likes en el momento de la consulta, lo que impide inferir validacion por parte de la comunidad.
- La puntuacion AML se describe de forma cualitativa; no se publican fuentes de etiquetas, umbrales, cobertura de sanciones ni metricas de error, por lo que no es apta como unica base para decisiones de cumplimiento.
- El contenido esta exclusivamente en chino, lo que limita su uso por equipos hispanohablantes sin traduccion.
- La model card incluye un enlace a un dominio externo (`tronaddrcheck.com`) y texto promocional; conviene tratar el repositorio como material de terceros no auditado.
- La propia model card incluye una advertencia de que el analisis es de solo lectura y no constituye asesoramiento de inversion, legal ni de cumplimiento.
- Riesgo de alucinacion: no aplica en el sentido de un LLM, pero si existe riesgo de interpretar la puntuacion de riesgo como una validacion definitiva de legitimidad de una direccion.
- Licencia MIT: permite uso comercial y modificacion, pero al no haber codigo ni pesos, su aplicabilidad practica es marginal.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sophiathomasai9178/tron-aml-zh-aml-f4de18
- Herramienta referenciada en la model card: https://tronaddrcheck.com/zh/?s=hf&c=aml
