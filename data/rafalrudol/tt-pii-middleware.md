# rafalrudol/tt-pii-middleware

## Resumen

TT PII Middleware es un servicio autoalojado de deteccion y redaccion de datos personales (PII) orientado a pasarelas de inferencia desplegadas en la Union Europea. Lo desarrolla rafalrudol dentro del proyecto thinking-typewriters/labs y se publica en Hugging Face bajo el identificador `rafalrudol/tt-pii-middleware`. No es un modelo generativo, sino un componente de token-classification y anonimizacion que se ejecuta como middleware HTTP (FastAPI) delante de un LLM para eliminar o pseudonimizar informacion sensible antes de que los prompts salgan de la VPC.

El sistema combina reconocedores deterministas basados en checksums (PESEL, NIP, REGON, DOWOD, IBAN polaco, tarjetas con Luhn, email) con reconocedores personalizados para telefonos, matriculas, codigos postales, direcciones, fechas de nacimiento y formas societarias, y anade NER estadistico mediante spaCy (`pl_core_news_md` y `en_core_web_sm`) para PERSON, LOCATION y ORG. Sobre esa base, Presidio Analyzer y Anonymizer aplican modos de enmascarado, reemplazo, hash o pseudonimizacion reversible con etiquetas del tipo `[LABEL_NNN]`.

Su relevancia actual radica en que cubre el hueco de deteccion de identificadores nacionales polacos que las librerias genericas de PII no reconocen, y lo hace con un contrato de API estable (`/v1/analyze`, `/v1/redact`, `/v1/anonymize`, `/v1/restore`, `/health`) y sin salida de red en tiempo de ejecucion, ya que los modelos de spaCy van empaquetados en la imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline hibrido: reconocedores por reglas y checksums + NER estadistico spaCy + Presidio Analyzer/Anonymizer sobre FastAPI |
| Parametros totales | No disponible (no es un modelo unico; agrega spaCy `pl_core_news_md` y `en_core_web_sm` junto con reconocedores propios) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no aplica; inferencia CPU con modelos spaCy empaquetados) |
| Idiomas soportados | Polaco (pl) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (modelos spaCy empaquetados en la imagen; el proyecto se distribuye como codigo fuente y contenedor) |

## Arquitectura y entrenamiento

El middleware no es un transformer entrenado de extremo a extremo, sino una cadena de cuatro capas. La primera es `pii-core` / `pii-presidio`, que valida checksums de PESEL, NIP, REGON, IBAN polaco, tarjetas (Luhn) y email. La segunda son reconocedores personalizados para DOWOD (checksum 7-3-1), telefonos polacos, matriculas, codigos postales, direcciones, control de fechas de nacimiento, KRS (opcional) y formas legales de empresa. La tercera capa es NER estadistico con spaCy (`pl_core_news_md` y `en_core_web_sm`) para PERSON, LOCATION y ORG "soft". La cuarta es Presidio Analyzer y Anonymizer, que aplica los modos mask, replace, hash y pseudonimizacion `[LABEL_NNN]`.

No se detalla en la informacion disponible el numero de tokens de entrenamiento ni si hubo RLHF o DPO; el componente estadistico son modelos spaCy preentrenados de terceros y los reconocedores propios son heuristicos y deterministas. La innovacion tecnica destacable es el uso de validacion por checksum para reducir falsos positivos en identificadores nacionales polacos, junto con la ausencia total de salida de red en tiempo de ejecucion, lo que permite desplegar el servicio en entornos aislados.

## Capacidades

- Deteccion de identificadores nacionales polacos: PESEL, NIP, REGON, DOWOD, KRS (opt-in), matriculas, codigos postales, direcciones y fechas de nacimiento.
- Deteccion de entidades universales: EMAIL, PHONE, IBAN y CARD.
- Validacion por checksum para PESEL, NIP, REGON, IBAN polaco, DOWOD y CARD (Luhn), con cero falsos positivos por checksum invalido en la evaluacion publicada.
- NER estadistico para PERSON, LOCATION y ORG mediante spaCy en polaco e ingles.
- Redaccion en modos replace, mask y hash.
- Pseudonimizacion reversible con etiquetas `[LABEL_NNN]` y endpoint `/v1/restore` para recuperar el texto original.
- API HTTP con endpoints `/v1/analyze`, `/v1/redact`, `/v1/anonymize`, `/v1/restore` y `/health`.
- Ejecucion sin salida de red: los modelos spaCy van empaquetados en la imagen.
- Registro de entidades por tipo y recuento, sin almacenar el texto de las entidades en los logs.

## Casos de uso

- Pasarela de inferencia LLM en la UE: el middleware se coloca delante del endpoint del modelo para redactar PESEL, NIP, IBAN o emails antes de que el prompt salga de la VPC, cumpliendo el requisito de que los datos sensibles no abandonen el perimetro.
- Atencion al cliente con datos polacos: al procesar conversaciones que incluyen identificadores nacionales, el sistema enmascara PESEL y NIP con validacion por checksum, lo que evita falsos positivos sobre numeros que no son identificadores reales.
- Pseudonimizacion reversible para analitica: mediante `/v1/anonymize` se sustituyen entidades por `[LABEL_NNN]` y se guarda el mapeo, de modo que un analista puede trabajar con el texto sin PII y recuperar el original con `/v1/restore` cuando sea necesario.
- Enmascarado de logs y trazas: antes de persistir prompts o respuestas en sistemas de observabilidad, se aplica `/v1/redact` en modo mask o hash para evitar que queden datos personales en los logs.
- Cumplimiento en sector financiero: la deteccion de IBAN polaco, tarjetas con Luhn y NIP permite filtrar datos de pago y fiscales en flujos de back office antes de enviarlos a un modelo externo.
- Procesamiento de documentos en entornos aislados: al no requerir salida de red, el servicio puede desplegarse en VPC sin acceso a Internet para redactar documentos que contienen DOWOD, direcciones y telefonos polacos.
- Preprocesado para pipelines de RAG: se redactan los documentos antes de indexarlos o de enviarlos al modelo generador, reduciendo la exposicion de PII en la base vectorial.

## Benchmarks y rendimiento

Evaluacion publicada con seed=42, n=3000 documentos y metrica de span exacto:

| Conjunto | Micro F1 | Notas |
|---|---:|---|
| Todas las etiquetas | 0.955 | Incluye NER "soft" |
| Conjunto publico (sin PERSON/ORG/ADDRESS) | ~1.00 | PESEL, NIP, REGON, IBAN, DOWOD, CARD, EMAIL, PHONE, POSTAL, KRS y DOB = 1.0; PLATE >= 0.97 |
| Falsos positivos por checksum invalido | 0 | PESEL, NIP, REGON, IBAN, DOWOD y CARD |

Las etiquetas "soft" son heuristicas: PERSON con F1 aproximado de 0.83, ORG con F1 aproximado de 0.78 usando patron de forma legal y ADDRESS con F1 aproximado de 0.93. El autor advierte explicitamente de que no deben presentarse como NER perfecto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el servicio esta pensado para ejecucion en CPU con modelos spaCy empaquetados (`pl_core_news_md` y `en_core_web_sm`).
- GPU recomendadas: no disponible; no se documenta uso de GPU.
- Cabe en GPU de consumo: no aplica, el despliegue es en CPU.
- Opciones de despliegue: servicio FastAPI autoalojado en contenedor, con modelos spaCy incluidos en la imagen; el repositorio incluye `make install`, `make eval` y `make eval-public`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Herramienta | Tipo | Cobertura de identificadores polacos | Licencia | Disponibilidad |
|---|---|---|---|---|
| TT PII Middleware | Middleware FastAPI + Presidio + spaCy | PESEL, NIP, REGON, DOWOD, KRS, matriculas, postal, direccion, DOB | Apache-2.0 | Codigo fuente en repositorio de Labs; acceso restringido tras la migracion a monorepo privado |
| Presidio (Microsoft) | Framework de deteccion y anonimizacion | Reconocedores genericos; sin checksums nacionales polacos por defecto | MIT | Publico en GitHub |
| spaCy `pl_core_news_md` | Modelo NER estadistico | PERSON, LOCATION, ORG en polaco; sin identificadores nacionales | MIT | Publico en GitHub y Hugging Face |
| Librerias de PII genericas basadas en regex | Reglas | Cobertura parcial y sin validacion por checksum | Variable | Publicas |

La ventaja diferencial de TT PII Middleware frente a Presidio y spaCy por separado es la capa de checksums y reconocedores nacionales polacos, que reduce los falsos positivos y cubre identificadores que las herramientas genericas no detectan.

## Limitaciones y advertencias

- La redaccion no equivale a cumplimiento del GDPR: persiste riesgo residual por ruido de OCR, codificaciones adversariales y reidentificacion a partir de contexto no PII.
- Los mapeos generados por `/v1/anonymize` permiten reidentificar; deben protegerse y no exponerse en logs ni en almacenamiento sin control de acceso.
- El NER "soft" (PERSON, ORG, ADDRESS) es heuristico y tiene F1 inferior al de los identificadores validados por checksum; no debe presentarse como NER perfecto.
- Los logs solo recogen tipos y recuentos de entidades, nunca el texto, pero el operador debe verificar que esta garantia se mantiene en su despliegue.
- El codigo fuente se migro a un monorepo privado de Labs el 2026-10-05; el acceso al codigo requiere permisos del repositorio, lo que limita la reproducibilidad publica.
- La evaluacion publicada se limita a 3000 documentos sinteticos con seed=42; no se documentan evaluaciones sobre conjuntos reales de produccion.
- El soporte linguistico se restringe a polaco e ingles; otros idiomas no estan cubiertos por los reconocedores ni por los modelos spaCy.
- Los despliegues en VPC de produccion y los datos de clientes no son publicos, por lo que no hay evidencia independiente de su comportamiento en escenarios reales.

## Enlaces

- Hugging Face: https://huggingface.co/rafalrudol/tt-pii-middleware
- Codigo fuente (Apache-2.0): https://github.com/thinking-typewriters/labs/tree/main/tt-pii-middleware
- Dataset sintetico: https://huggingface.co/datasets/rafalrudol/pl-pii-synthetic-v1
- Metrics Space: https://huggingface.co/spaces/rafalrudol/pl-pii-metrics
- Redact demo: https://huggingface.co/spaces/rafalrudol/pl-pii-redact-demo
